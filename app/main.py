"""NyayaSetu - local FastAPI server.   Run:  uvicorn main:app --port 8000"""
import datetime as dt
import re
import json
import tempfile
from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import knowledge as K
import explain as X
import phrases_a
from encoder import embed
from pdfgen import build_html, build_narrative

HERE = Path(__file__).parent
app = FastAPI(title="NyayaSetu")
_m = joblib.load(HERE / "model.joblib")
TFIDF, HEAD, W, CLASSES = _m["tfidf"], _m["head"], _m["W"], _m["classes"]
METRICS = json.loads((HERE / "metrics.json").read_text(encoding="utf-8"))

WORD_VEC = TFIDF.named_steps["f"].transformer_list[0][1]
N_WORD = len(WORD_VEC.vocabulary_)
INV_VOCAB = {i: w for w, i in WORD_VEC.vocabulary_.items()}
STOP = set("the a an and or of to in on at my me i was is it he she they we you for with from by as that this had have has not no but so"
           " when while after before then there their his her our your them been were are be do did does into out up over also only got down near"
           " noticed yesterday today last night morning evening sir please help what should man someone person very much can will would just get went came".split())


def detect_lang(t: str) -> str:
    dev = sum(1 for c in t if "ऀ" <= c <= "ॿ")
    kan = sum(1 for c in t if "ಀ" <= c <= "೿")
    if kan > 3 and kan >= dev: return "kn"
    if dev > 3: return "hi"
    return "en"


def evidence_words(text: str, cls: str, k=5):
    x = WORD_VEC.transform([text])
    if x.nnz == 0: return []
    ci = list(TFIDF.classes_).index(cls)
    coef = TFIDF.named_steps["clf"].coef_[ci][:N_WORD]
    contrib = x.multiply(coef).tocoo()
    pairs = sorted(((v, INV_VOCAB[j]) for j, v in zip(contrib.col, contrib.data)), reverse=True)
    out, top = [], None
    for v, w in pairs:
        if v <= 0 or len(w) < 3 or w in STOP or " " in w: continue
        top = top or v
        if v < 0.25 * top: break
        out.append(w)
        if len(out) == k: break
    return out


CONNECTORS = (r"\b(?:and|but|also|while|then|plus|as well as|after that|meanwhile)\b"
              r"|(?:और|तथा|लेकिन|फिर|साथ ही|ಮತ್ತು|ಹಾಗೂ|ಆದರೆ|ನಂತರ|ಜೊತೆಗೆ)")


def split_clauses(text: str):
    """Split a story into clauses at sentence ends, commas and connectors (en / hi / kn)."""
    parts = re.split(r"[.!?;\u0964\n]+|,|" + CONNECTORS, text, flags=re.I)
    minw = 3 if re.search(r"[\u0900-\u097f\u0c80-\u0cff]", text) else 4   # Hindi / Kannada pack more meaning per word
    out = []
    for part in parts:
        part = (part or "").strip(" -\u2013\u2014:\"'\u201c\u201d")
        if len(part.split()) >= minw:
            out.append(part)
    return out


def build_incidents(text: str, ui: str):
    """One entry per clause: its top-3 offence options and whether the top one is clearly ahead."""
    clauses = split_clauses(text)
    if len(clauses) < 2:
        return []
    P = W * HEAD.predict_proba(embed(clauses)) + (1 - W) * TFIDF.predict_proba(clauses)
    out = []
    for clause, p in zip(clauses, P):
        o = np.argsort(p)[::-1][:3]
        opts = []
        for i in o:
            v = K.offence_view(CLASSES[i], ui)
            opts.append(dict(id=v["id"], name=v["name"], bns=v["bns"], doc=v["doc"], prob=round(float(p[i]), 3)))
        out.append(dict(clause=clause, options=opts, likely=bool(p[o[0]] >= 0.25 and p[o[0]] >= 1.4 * p[o[1]])))
    return out


class AnalyzeIn(BaseModel):
    text: str
    lang: str | None = None


@app.post("/api/analyze")
def analyze(body: AnalyzeIn):
    text = body.text.strip()
    if len(text) < 8:
        raise HTTPException(400, "Please describe what happened in a sentence or two.")
    ui = body.lang if body.lang in ("en", "hi", "kn") else detect_lang(text)
    p = W * HEAD.predict_proba(embed([text])) + (1 - W) * TFIDF.predict_proba([text])
    p = p[0]
    order = np.argsort(p)[::-1][:4]
    cands = []
    for r, i in enumerate(order):
        v = K.offence_view(CLASSES[i], ui)
        v["prob"] = round(float(p[i]), 3)
        v["words"] = evidence_words(text, CLASSES[i]) if r < 2 else []
        cands.append(v)
    return dict(detected_lang=detect_lang(text), ui_lang=ui, candidates=cands,
                low_confidence=bool(p[order[0]] < 0.30), incidents=build_incidents(text, ui),
                questions=K.questions_for([cands[0]["id"]], ui))


class QIn(BaseModel):
    offences: list[str]
    lang: str = "en"


@app.post("/api/questions")
def questions(b: QIn):
    if not b.offences or any(o not in K.OFFENCES for o in b.offences):
        raise HTTPException(400, "unknown offence")
    return dict(questions=K.questions_for(b.offences, b.lang), offences=[K.offence_view(o, b.lang) for o in b.offences])


@app.get("/api/meta")
def meta():
    return dict(offences=[dict(id=k, name=v["name"]) for k, v in K.OFFENCES.items()], metrics=METRICS, helplines=K.HELPLINES)


# Keep Chromium small: one process, no GPU/extensions/shared-memory file. The host may only have 512 MB.
LEAN_CHROMIUM = ["--single-process", "--no-zygote", "--disable-gpu", "--disable-dev-shm-usage", "--disable-extensions",
                 "--disable-background-networking", "--mute-audio", "--js-flags=--max-old-space-size=96"]


def render_pdf(html_path: Path, pdf_path: Path):
    """HTML -> A4 PDF with headless Chromium (bundled, or the machine's Chrome / Edge)."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser, errs = None, []
        for kw in ({}, {"channel": "chrome"}, {"channel": "msedge"}, {"executable_path": "/opt/pw-browsers/chromium"}):
            try:
                browser = pw.chromium.launch(args=LEAN_CHROMIUM, **kw); break
            except Exception as ex:
                errs.append(str(ex)[:120])
        if browser is None:
            raise RuntimeError("no Chromium/Chrome/Edge found: " + " | ".join(errs))
        page = browser.new_page()
        page.goto(html_path.as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        page.pdf(path=str(pdf_path), format="A4", print_background=True,
                 margin=dict(top="14mm", bottom="14mm", left="14mm", right="14mm"))
        browser.close()


class DocIn(BaseModel):
    offences: list[str]
    answers: dict[str, str] = {}
    story: str = ""
    narrative: str | None = None
    lang: str = "en"


@app.post("/api/draft")
def draft(b: DocIn):
    return dict(narrative=build_narrative(b.offences, b.answers, b.story))


@app.post("/api/pdf")
def pdf(b: DocIn):
    narrative = b.narrative or build_narrative(b.offences, b.answers, b.story)
    html = build_html(b.offences, b.answers, b.story, narrative, HERE / "static" / "fonts")
    with tempfile.TemporaryDirectory() as td:
        hp, pp = Path(td) / "doc.html", Path(td) / "doc.pdf"
        hp.write_text(html, encoding="utf-8")
        try:
            render_pdf(hp, pp)
        except Exception as ex:
            raise HTTPException(500, "PDF rendering failed: " + str(ex)[-300:])
        data = pp.read_bytes()
    name = f"complaint-draft-{dt.date.today().isoformat()}.pdf"
    return Response(data, media_type="application/pdf", headers={"Content-Disposition": f'attachment; filename="{name}"'})


def _classify_narr(text, lang):
    p = (W * HEAD.predict_proba(embed([text])) + (1 - W) * TFIDF.predict_proba([text]))[0]
    i = int(np.argmax(p))
    if p[i] < 0.30 or CLASSES[i] == "civil_dispute":
        return None
    v = K.offence_view(CLASSES[i], lang)
    return dict(id=CLASSES[i], name=v["name"], bns=v["bns"], prob=round(float(p[i]), 3))


def _extract_text(name: str, data: bytes) -> str:
    n = (name or "").lower()
    if n.endswith(".pdf") or data[:4] == b"%PDF":
        from pypdf import PdfReader
        import io
        try:
            rd = PdfReader(io.BytesIO(data))
            return "\n".join((pg.extract_text() or "") for pg in rd.pages[:30])
        except Exception:
            raise HTTPException(400, "Could not read this PDF. Try a clearer copy, or paste the text.")
    if n.endswith(".docx") or data[:2] == b"PK":
        import io, zipfile
        try:
            xml = zipfile.ZipFile(io.BytesIO(data)).read("word/document.xml").decode("utf-8", "ignore")
        except Exception:
            raise HTTPException(400, "Could not read this Word file.")
        xml = re.sub(r"</w:p>", "\n", xml)
        return re.sub(r"<[^>]+>", "", xml)
    if n.endswith((".txt", ".md", ".text")):
        for enc in ("utf-8", "utf-16", "latin-1"):
            try:
                return data.decode(enc)
            except Exception:
                pass
    raise HTTPException(415, "Unsupported file type. Upload a PDF, Word or text file, a photo (read in your browser), or paste the text.")


class ExplainIn(BaseModel):
    text: str
    lang: str = "en"


def _finish_explain(text: str, lang: str, scanned: bool = False):
    text = (text or "").strip()
    if len(text) < 40:
        raise HTTPException(422, "scanned" if scanned else "We could not find enough text. Paste the text, or upload a clear photo.")
    ui = lang if lang in ("en", "hi", "kn") else "en"
    out = X.explain(text[:60000], ui, _classify_narr)
    out["text"] = text[:6000]
    return out


@app.post("/api/explain")
def explain_text(b: ExplainIn):
    return _finish_explain(b.text, b.lang)


@app.post("/api/explain_file")
async def explain_file(request: Request, name: str = "", lang: str = "en"):
    data = await request.body()
    if len(data) > 12_000_000:
        raise HTTPException(413, "File is too large (limit 12 MB).")
    return _finish_explain(_extract_text(name, data), lang, scanned=True)


@app.get("/api/sample/{name}")
def sample(name: str):
    if name not in ("fir", "notice"):
        raise HTTPException(404, "no such sample")
    return Response((HERE / "samples" / f"sample_{name}.txt").read_text(encoding="utf-8"), media_type="text/plain; charset=utf-8")


@app.get("/api/offences")
def offences_list(lang: str = "en"):
    ui = lang if lang in ("en", "hi", "kn") else "en"
    return [K.offence_view(k, ui) for k in K.OFFENCES]


@app.get("/api/offence/{oid}")
def offence_page(oid: str, lang: str = "en"):
    if oid not in K.OFFENCES:
        raise HTTPException(404, "unknown offence")
    ui = lang if lang in ("en", "hi", "kn") else "en"
    v = K.offence_view(oid, ui)
    ex = []
    pa = phrases_a.PA.get(oid, {})
    for sent in (pa.get(ui) or pa.get("en") or []):
        sent = sent.replace("{o}", {"en": "phone", "hi": "फ़ोन", "kn": "ಫೋನ್"}[ui] if sent in (pa.get(ui) or []) else "phone")
        if "{" not in sent and 25 < len(sent) < 190:
            ex.append(sent)
        if len(ex) == 4:
            break
    want = set(K.OFFENCES[oid].get("qs", []))
    qs = [q["label"] for q in K.questions_for([oid], ui) if q["id"] in want][:9]
    return dict(offence=v, examples=ex, questions=qs)


app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")


@app.get("/")
def index():
    return FileResponse(HERE / "static" / "index.html", headers={"Cache-Control": "no-store"})
