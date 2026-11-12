"""Build the synthetic multilingual dataset, train the classifier, evaluate on held-out phrases.

    python train.py

Outputs: data/train.csv, data/test.csv, model.joblib, metrics.json
"""
import csv, json, random, re
from pathlib import Path

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.pipeline import FeatureUnion, Pipeline

from encoder import embed
from phrases_a import PA
from phrases_b import PB
from phrases_c import PC

HERE = Path(__file__).parent
PH = {**PA, **PB}
for _lab,_d in PC.items():          # extra training-only phrases (third-person victims)
    for _k in ('en','hi','kn'): PH[_lab][_k] = PH[_lab][_k] + _d[_k]
random.seed(7)

OBJECTS = {
    "en": ["phone", "wallet", "bag", "laptop", "gold chain", "purse", "watch", "mobile", "passport", "handbag"],
    "hi": ["फोन", "पर्स", "बैग", "लैपटॉप", "सोने की चेन", "घड़ी", "मोबाइल", "पासपोर्ट", "बटुआ"],
    "kn": ["ಫೋನ್", "ಪರ್ಸ್", "ಬ್ಯಾಗ್", "ಲ್ಯಾಪ್‌ಟಾಪ್", "ಚಿನ್ನದ ಸರ", "ಗಡಿಯಾರ", "ಮೊಬೈಲ್", "ಪಾಸ್‌ಪೋರ್ಟ್"],
}
PLACES = ["Majestic", "Koramangala", "Indiranagar", "Whitefield", "Jayanagar", "KR Puram",
          "Electronic City", "Yelahanka", "HSR Layout", "Malleshwaram", "Marathahalli", "Bengaluru"]
OPEN = {
    "en": ["", "", "", "", "Sir, ", "Hello, ", "Yesterday ", "Last night ", "Please help me. ", "I want to complain. ", "Madam, ", "Today morning ", "Hi. "],
    "hi": ["", "", "", "", "सर, ", "नमस्ते, ", "कल ", "कल रात ", "कृपया मदद करें। ", "मुझे शिकायत करनी है। ", "आज सुबह "],
    "kn": ["", "", "", "", "ಸರ್, ", "ನಮಸ್ಕಾರ, ", "ನಿನ್ನೆ ", "ನಿನ್ನೆ ರಾತ್ರಿ ", "ದಯವಿಟ್ಟು ಸಹಾಯ ಮಾಡಿ. ", "ನಾನು ದೂರು ಕೊಡಬೇಕು. ", "ಇಂದು ಬೆಳಿಗ್ಗೆ "],
}
CLOSE = {
    "en": ["", "", "", " Please help.", " What should I do?", " I am very scared.", " I need to file a case.", " This happened yesterday.", " Kindly guide me.", " I don't know the law."],
    "hi": ["", "", "", " कृपया मदद करें।", " मैं क्या करूं?", " मुझे बहुत डर लग रहा है।", " केस दर्ज कराना है।", " कल की बात है।"],
    "kn": ["", "", "", " ದಯವಿಟ್ಟು ಸಹಾಯ ಮಾಡಿ.", " ನಾನು ಏನು ಮಾಡಬೇಕು?", " ನನಗೆ ತುಂಬಾ ಭಯವಾಗಿದೆ.", " ಕೇಸ್ ದಾಖಲಿಸಬೇಕು.", " ನಿನ್ನೆ ನಡೆದ ಘಟನೆ."],
}
IN_WORD = {"en": " near {p}.", "hi": " ({p} के पास)", "kn": " ({p} ಬಳಿ)"}


def typo(s: str) -> str:
    """Cheap noise: swap/drop a character in a few Latin words."""
    words = s.split(" ")
    for _ in range(random.choice([0, 0, 1, 2])):
        i = random.randrange(len(words))
        w = words[i]
        if len(w) > 4 and w.isascii():
            j = random.randrange(1, len(w) - 2)
            w = w[:j] + w[j + 1] + w[j] + w[j + 2:] if random.random() < .5 else w[:j] + w[j + 1:]
            words[i] = w
    return " ".join(words)


def fill(t: str, lang: str) -> str:
    return t.replace("{o}", random.choice(OBJECTS[lang]))


def variant(t: str, lang: str, noisy=True) -> str:
    s = fill(t, lang)
    pre = random.choice(OPEN[lang]) if noisy else ""
    if pre and pre.endswith(" ") and not pre.rstrip().endswith((".", "?", ",")) and lang == "en":
        s = s[0].lower() + s[1:] if not s.startswith("I ") else s
    s = pre + s
    if noisy:
        s += random.choice(CLOSE[lang])
        if random.random() < .3:
            s += IN_WORD[lang].format(p=random.choice(PLACES))
        if lang == "en":
            if random.random() < .25: s = s.lower()
            s = typo(s)
    return s.strip()


def build(n_per_phrase=28):
    train, test = [], []
    for label, d in PH.items():
        for lang in ("en", "hi", "kn"):
            for t in d[lang]:
                seen = set()
                for _ in range(n_per_phrase):
                    v = variant(t, lang)
                    if v not in seen:
                        seen.add(v); train.append((v, label, lang))
        for lang, key in (("en", "te"), ("hi", "th"), ("kn", "tk")):
            for t in d[key]:
                # test sentences: a couple of plain fills plus lightly-noised versions
                for noisy in (False, False, True):
                    test.append((variant(t, lang, noisy), label, lang))
    random.shuffle(train)
    return train, test


def make_pipeline():
    feats = FeatureUnion([
        ("word", TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=1,
                                 token_pattern=r"(?u)[\wऀ-ॿಀ-೿]+")),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True, min_df=2)),
    ])
    return Pipeline([("f", feats), ("clf", LogisticRegression(C=20, max_iter=3000))])


def dump(rows, name):
    p = HERE / "data"; p.mkdir(exist_ok=True)
    with open(p / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["text", "label", "lang"]); w.writerows(rows)


def evaluate(name, proba, classes, yte, lte):
    top1 = [classes[p.argmax()] for p in proba]
    top3 = [[classes[i] for i in p.argsort()[::-1][:3]] for p in proba]
    idx = range(len(yte))
    a1 = lambda ii: sum(top1[i] == yte[i] for i in ii) / max(1, len(ii))
    a3 = lambda ii: sum(yte[i] in top3[i] for i in ii) / max(1, len(ii))
    r = {"top1": round(a1(list(idx)), 3), "top3": round(a3(list(idx)), 3),
         "by_language": {l: {"top1": round(a1([i for i in idx if lte[i] == l]), 3),
                             "top3": round(a3([i for i in idx if lte[i] == l]), 3)} for l in ("en", "hi", "kn")}}
    print(name, json.dumps(r, ensure_ascii=False))
    return r, top1


if __name__ == "__main__":
    train, test = build()
    # keep classes balanced: classes that received extra phrases must not outweigh the others
    _by = {}
    for _r in train: _by.setdefault(_r[1], []).append(_r)
    random.seed(11); train = []
    for _lab, _rows in _by.items():
        random.shuffle(_rows); train += _rows[:340]
    random.shuffle(train)
    dump(train, "train.csv"); dump(test, "test.csv")
    Xtr, ytr = [r[0] for r in train], [r[1] for r in train]
    Xte, yte, lte = [r[0] for r in test], [r[1] for r in test], [r[2] for r in test]

    # 1) sparse lexical model (word + char n-grams)
    tfidf = make_pipeline().fit(Xtr, ytr)
    classes = list(tfidf.classes_)

    # 2) dense multilingual encoder + trained linear head
    sub = random.sample(range(len(train)), 3600)
    print("embedding", len(sub), "train +", len(Xte), "test sentences ...")
    Etr = embed([Xtr[i] for i in sub]); ysub = [ytr[i] for i in sub]
    Ete = embed(Xte)
    head = LogisticRegression(C=30, max_iter=4000).fit(Etr, ysub)
    assert list(head.classes_) == classes

    p_t, p_e = tfidf.predict_proba(Xte), head.predict_proba(Ete)
    W = 0.7  # weight on the encoder head
    p_h = W * p_e + (1 - W) * p_t
    m = {"train_examples": len(train), "test_examples": len(test), "n_classes": len(classes), "hybrid_weight_encoder": W}
    m["tfidf_only"], _ = evaluate("tfidf ", p_t, classes, yte, lte)
    m["encoder_only"], _ = evaluate("e5    ", p_e, classes, yte, lte)
    m["hybrid"], top1 = evaluate("hybrid", p_h, classes, yte, lte)
    m["note"] = "Test = hand-written phrases never used for training. Training data is synthetic (template + noise)."
    errs = [(yte[i], top1[i], Xte[i]) for i in range(len(yte)) if top1[i] != yte[i]]
    m["sample_errors"] = [{"true": a, "pred": b, "text": c} for a, b, c in errs[:30]]
    (HERE / "metrics.json").write_text(json.dumps(m, indent=1, ensure_ascii=False), encoding="utf-8")
    joblib.dump({"tfidf": tfidf, "head": head, "W": W, "classes": classes}, HERE / "model.joblib")
    print("errors:", len(errs))
    for a, b, c in errs[:25]:
        print(f"  true={a:18s} pred={b:18s} | {c[:80]}")
