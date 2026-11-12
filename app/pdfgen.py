"""Builds the complaint narrative and the printable HTML (complaint letter + FIR information sheet)."""
import datetime as dt
import html
from pathlib import Path

import knowledge as K

# Bilingual (English / Kannada) labels - Karnataka police forms are conventionally bilingual.
KN = {
    "District": "ಜಿಲ್ಲೆ", "Police Station": "ಪೊಲೀಸ್ ಠಾಣೆ", "Year": "ವರ್ಷ", "FIR No.": "ಎಫ್‌ಐಆರ್ ಸಂ.", "Date": "ದಿನಾಂಕ",
    "Acts & Sections": "ಕಾಯ್ದೆ ಮತ್ತು ಸೆಕ್ಷನ್‌ಗಳು", "Occurrence of offence": "ಅಪರಾಧ ನಡೆದ ದಿನಾಂಕ/ಸಮಯ",
    "Information received at P.S.": "ಠಾಣೆಗೆ ಮಾಹಿತಿ ಬಂದ ಸಮಯ", "Type of information": "ಮಾಹಿತಿಯ ಪ್ರಕಾರ", "Written": "ಲಿಖಿತ",
    "Place of occurrence": "ಘಟನೆ ನಡೆದ ಸ್ಥಳ", "Complainant / Informant": "ದೂರುದಾರರು / ಮಾಹಿತಿದಾರರು", "Name": "ಹೆಸರು",
    "Father's / Husband's name": "ತಂದೆ / ಪತಿಯ ಹೆಸರು", "Age": "ವಯಸ್ಸು", "Gender": "ಲಿಂಗ", "Nationality": "ರಾಷ್ಟ್ರೀಯತೆ",
    "Occupation": "ವೃತ್ತಿ", "Address": "ವಿಳಾಸ", "Phone": "ದೂರವಾಣಿ", "Accused (known / suspected / unknown)": "ಆರೋಪಿ (ತಿಳಿದ / ಶಂಕಿತ / ಅಪರಿಚಿತ)",
    "Reasons for delay in reporting": "ವರದಿ ಮಾಡಲು ವಿಳಂಬಕ್ಕೆ ಕಾರಣ", "Properties stolen / involved": "ಕಳುವಾದ / ಒಳಗೊಂಡ ಆಸ್ತಿ",
    "Total value (Rs)": "ಒಟ್ಟು ಮೌಲ್ಯ (ರೂ)", "Witnesses": "ಸಾಕ್ಷಿಗಳು", "FIR contents": "ಎಫ್‌ಐಆರ್ ವಿಷಯ",
    "Action taken": "ಕೈಗೊಂಡ ಕ್ರಮ", "Signature of complainant": "ದೂರುದಾರರ ಸಹಿ", "Signature of Officer-in-charge": "ಠಾಣಾಧಿಕಾರಿಯ ಸಹಿ",
    "For police use": "ಪೊಲೀಸ್ ಬಳಕೆಗೆ", "Other details": "ಇತರ ವಿವರಗಳು", "Day / Date / Time": "ದಿನ / ದಿನಾಂಕ / ಸಮಯ",
}
SHORT = {
    "s_items": "Items / value", "s_total": "Total value (Rs)", "s_weapon": "Weapon / object used", "s_injury": "Injuries / treatment",
    "s_vehicle": "Vehicle", "s_vehicle2": "Other vehicle", "s_txn": "Payment details", "s_platform": "Phone / app / profile used",
    "s_evidence": "Proof available", "s_cctv": "CCTV", "s_relation": "Relationship with the other person", "s_threat": "What was said / done",
    "s_entry": "Manner of entry", "s_lastseen": "Last seen", "s_age": "Age of affected person", "s_missing_desc": "Description",
    "s_marriage": "Marriage / harassment", "s_children": "Children", "s_ids": "Identification numbers", "s_cheque": "Cheque details",
    "s_publish": "Where / when published", "s_count": "Number of persons involved", "s_police_called": "Already informed",
    "s_medical": "Medical examination", "s_demand": "Demand made", "s_agreement": "Agreement / receipts", "s_transport": "Bus / metro / auto details",
    "s_escape": "Escape direction / vehicle", "s_property": "Property / document details", "s_docs": "Forged document",
    "s_previous": "Earlier complaints", "s_duration": "Duration / place kept",
}
BLANK = "&nbsp;"  # printed as an empty line to fill by hand


def e(s):  # html-escape, keep line breaks
    return html.escape(s or "").replace("\n", "<br>")


def v(a, k, default=""):
    return (a.get(k) or "").strip() or default


def _fmt_date(s):
    try:
        return dt.date.fromisoformat(s).strftime("%d-%m-%Y")
    except Exception:
        return s


def sections_text(offence_ids):
    parts = []
    for oid in offence_ids:
        o = K.OFFENCES[oid]
        if o["bns"] in ("-", ""): continue
        s = f"BNS {o['bns']}"
        if o["ipc"] not in ("-", "") and not o["ipc"].startswith("("): s += f" [old IPC {o['ipc']}]"
        if o["other"] and o["other"] != "Not an offence": s += f"; {o['other']}"
        parts.append(s)
    return "; ".join(parts)


def build_narrative(offence_ids, a, story):
    o = K.OFFENCES[offence_ids[0]]
    doc = o["doc"]
    name, addr, phone = v(a, "c_name", "____________"), v(a, "c_addr", "____________"), v(a, "c_phone", "____________")
    when = _fmt_date(v(a, "i_date", "____________"))
    t = v(a, "i_time")
    place = v(a, "i_place", "____________")
    L = []
    who = f"I, {name}"
    if v(a, "c_father"): who += f" (father's/husband's name: {v(a, 'c_father')})"
    if v(a, "c_age"): who += f", aged {v(a, 'c_age')} years"
    if v(a, "c_occ"): who += f", {v(a, 'c_occ')}"
    who += f", residing at {addr}, mobile {phone},"
    if doc == "lost":
        L.append(f"{who} wish to report that I have lost the following on {when}" + (f" at about {t}" if t else "") + f", near/at {place}.")
    elif doc == "missing":
        L.append(f"{who} wish to report that the person described below has been missing since {when}" + (f" (about {t})" if t else "") + f", last seen at {place}.")
    else:
        L.append(f"{who} wish to report the following incident that took place on {when}" + (f" at about {t}" if t else "") + f" at {place}.")
    if story.strip():
        L.append("What happened (in my own words):\n“" + story.strip() + "”")
    detail_ids = [q for q in K.QUESTIONS if q.startswith("s_")]
    lines = []
    for qid in detail_ids:
        if v(a, qid):
            lines.append(f"- {SHORT.get(qid, K.QUESTIONS[qid]['label']['en'])}: {v(a, qid)}")
    if lines:
        L.append("Further details:\n" + "\n".join(lines))
    if doc in ("fir", "ncr"):
        acc = []
        if v(a, "acc_known"): acc.append(v(a, "acc_known"))
        if v(a, "acc_details"): acc.append(v(a, "acc_details"))
        if acc: L.append("Person(s) involved: " + " - ".join(acc) + ".")
        if v(a, "witness"): L.append("Witnesses: " + v(a, "witness") + ".")
    if v(a, "delay"): L.append("Reason for delay in reporting: " + v(a, "delay") + ".")
    sec = sections_text(offence_ids)
    if doc == "fir":
        L.append(f"I request that my complaint be registered as an FIR under the applicable provisions of law (provisionally: {sec}) and investigated. "
                 "I also request a free copy of the FIR. The above is true to the best of my knowledge and belief.")
    elif doc == "ncr":
        L.append(f"I request that my complaint be recorded and appropriate action taken (provisionally: {sec}); if the offence is non-cognizable, "
                 "I request that it be entered in the station register and that I be given the information and guidance to approach the Magistrate. "
                 "The above is true to the best of my knowledge and belief.")
    elif doc == "lost":
        L.append("I request that a lost-property report be issued so that I can apply for duplicates and complete insurance/SIM formalities. "
                 "I state that the article(s) were lost and not stolen/taken by anyone to the best of my knowledge.")
    else:
        L.append("I request that a missing-person complaint be registered immediately and that all steps be taken to trace the person. "
                 "I will provide a recent photograph. The above is true to the best of my knowledge and belief.")
    return "\n\n".join(L)


CSS = """
@font-face{font-family:NS;src:url('{F}/noto-sans-latin-400-normal.woff2');font-weight:400}
@font-face{font-family:NS;src:url('{F}/noto-sans-latin-700-normal.woff2');font-weight:700}
@font-face{font-family:NS;src:url('{F}/noto-sans-devanagari-devanagari-400-normal.woff2');font-weight:400;unicode-range:U+0900-097F}
@font-face{font-family:NS;src:url('{F}/noto-sans-devanagari-devanagari-700-normal.woff2');font-weight:700;unicode-range:U+0900-097F}
@font-face{font-family:NS;src:url('{F}/noto-sans-kannada-kannada-400-normal.woff2');font-weight:400;unicode-range:U+0C80-0CFF}
@font-face{font-family:NS;src:url('{F}/noto-sans-kannada-kannada-700-normal.woff2');font-weight:700;unicode-range:U+0C80-0CFF}
*{box-sizing:border-box}
body{font-family:NS,sans-serif;font-size:10.5pt;line-height:1.5;color:#111;margin:0}
h1{font-size:14pt;margin:0 0 2pt} h2{font-size:12pt;margin:0 0 6pt}
.sub{color:#444;font-size:9pt}
.page{page-break-after:always} .page:last-child{page-break-after:auto}
.hdr{text-align:center;border-bottom:2px solid #111;padding-bottom:6pt;margin-bottom:10pt}
.meta{display:flex;justify-content:space-between;margin:8pt 0}
.body p{margin:0 0 8pt;white-space:pre-wrap;text-align:justify}
table{width:100%;border-collapse:collapse;font-size:9pt;line-height:1.35}
td,th{border:1px solid #333;padding:2.5pt 5pt;vertical-align:top}
td.n{width:5%;text-align:center;font-weight:700} td.l{width:33%} td.l small{color:#444;font-size:8pt}
td.p{background:#efefef}
.pol{background:#efefef;color:#333;font-size:8.5pt}
.sig{display:flex;justify-content:space-between;margin-top:34pt}
.sig div{width:44%;border-top:1px solid #111;padding-top:3pt;text-align:center;font-size:9pt}
.note{margin-top:12pt;font-size:8pt;color:#555;border-top:1px dashed #999;padding-top:5pt}
.enc{margin-top:10pt;font-size:9.5pt}
"""


def lab(t):
    k = KN.get(t, "")
    return f"{e(t)} <small>/ {k}</small>" if k else e(t)


def row(n, label, value="", police=False):
    cls = ' class="p"' if police else ""
    val = value if value else BLANK
    return f"<tr><td class='n'>{n}</td><td class='l'>{lab(label)}</td><td{cls}>{val}</td></tr>"


def build_html(offence_ids, a, story, narrative, font_dir: Path):
    o = K.OFFENCES[offence_ids[0]]
    doc = o["doc"]
    today = dt.date.today()
    ps = v(a, "i_ps")
    titles = {"fir": "Complaint for registration of FIR", "ncr": "Complaint / information (non-cognizable offence)",
              "lost": "Application for lost-property report", "missing": "Missing-person complaint"}
    off_names = ", ".join(K.OFFENCES[i]["name"][0] for i in offence_ids)
    sec = sections_text(offence_ids)
    css = CSS.replace("{F}", font_dir.as_uri())

    p1 = f"""
<div class="page">
 <div class="hdr"><h1>{e(titles[doc])}</h1>
 <div class="sub">Bengaluru City &middot; Karnataka &middot; Under Section 173 BNSS, 2023 (formerly Section 154 CrPC)</div></div>
 <div>To,<br>The Station House Officer,<br>{e(ps) if ps else '______________________'} Police Station,<br>Bengaluru City, Karnataka.</div>
 <div class="meta"><span>Date: {today.strftime('%d-%m-%Y')}</span><span>Place: Bengaluru</span></div>
 <p><b>Subject:</b> {e(off_names)} &mdash; request to register / record the complaint.</p>
 <div class="body">{''.join(f'<p>{e(par)}</p>' for par in narrative.split(chr(10)*2))}</div>
 <div class="sig"><div>Signature of complainant<br>{e(v(a,'c_name'))}<br>Mobile: {e(v(a,'c_phone'))}</div><div>Received by (Police)<br>Name / Rank / Date &amp; Time</div></div>
 <div class="enc"><b>Enclosures (tick):</b> &#9744; ID proof &nbsp; &#9744; Address proof &nbsp; &#9744; Photos / screenshots &nbsp; &#9744; Bills / documents &nbsp; &#9744; Medical report</div>
 <div class="note">Draft prepared by NyayaSetu from the complainant's own answers. Legal sections shown are provisional suggestions; the police officer decides the final sections.
 This is not legal advice.</div>
</div>"""

    if doc == "lost":
        items = v(a, "s_items") ; ids = v(a, "s_ids")
        p2 = f"""
<div class="page"><div class="hdr"><h1>Lost-property particulars</h1><div class="sub">ಕಳೆದುಹೋದ ವಸ್ತುವಿನ ವಿವರ</div></div>
<table>
{row(1, 'Name', e(v(a,'c_name')))}{row(2, "Father's / Husband's name", e(v(a,'c_father')))}{row(3,'Address', e(v(a,'c_addr')))}{row(4,'Phone', e(v(a,'c_phone')))}
{row(5,'Day / Date / Time', e(f"{_fmt_date(v(a,'i_date'))} {v(a,'i_time')}"))}{row(6,'Place of occurrence', e(v(a,'i_place')))}
{row(7,'Properties stolen / involved', e(items))}{row(8,'Other details', e(ids + (chr(10)+v(a,'s_lastseen') if v(a,'s_lastseen') else '')))}
{row(9,'Total value (Rs)', e(v(a,'s_total')))}
{row('', 'Report no. / date / officer', '', True)}
</table>
<div class="sig"><div>Signature of complainant</div><div>Signature of Officer-in-charge</div></div></div>"""
    else:
        place_full = v(a, "i_place")
        occ = f"{_fmt_date(v(a,'i_date'))} {v(a,'i_time')}".strip()
        acc = " - ".join(x for x in (v(a, "acc_known"), v(a, "acc_details")) if x)
        props = v(a, "s_items") or v(a, "s_vehicle") or v(a, "s_docs")
        p2 = f"""
<div class="page"><div class="hdr"><h1>FIRST INFORMATION REPORT &mdash; information sheet</h1>
<div class="sub">ಪ್ರಥಮ ಮಾಹಿತಿ ವರದಿ &middot; Integrated Form (IF1) layout &middot; Section 173 BNSS, 2023 &middot; Fields shaded grey are for police use</div></div>
<table>
<tr><td class="n">1</td><td class="l">{lab('District')}</td><td>Bengaluru City</td></tr>
{row('', 'Police Station', e(ps))}
{row('', 'Year', str(today.year))}
{row('', 'FIR No.', '', True)}{row('', 'Date', '', True)}
{row(2, 'Acts & Sections', e(sec) + '<br><small>(provisional - to be finalised by police)</small>')}
{row(3, 'Occurrence of offence', e(occ))}
{row('', 'Information received at P.S.', '', True)}
{row(4, 'Type of information', 'Written')}
{row(5, 'Place of occurrence', e(place_full) + '<br><small>Direction &amp; distance from P.S. / Beat no.: (police)</small>')}
{row(6, 'Complainant / Informant', '<b>' + e(v(a,'c_name')) + '</b>')}
{row('', "Father's / Husband's name", e(v(a,'c_father')))}
{row('', 'Age', e(v(a,'c_age')))}{row('', 'Gender', e(v(a,'c_gender')))}
{row('', 'Nationality', 'Indian')}{row('', 'Occupation', e(v(a,'c_occ')))}
{row('', 'Address', e(v(a,'c_addr')))}{row('', 'Phone', e(v(a,'c_phone')))}
{row(7, 'Accused (known / suspected / unknown)', e(acc))}
{row(8, 'Reasons for delay in reporting', e(v(a,'delay')))}
{row(9, 'Properties stolen / involved', e(props))}
{row(10, 'Total value (Rs)', e(v(a,'s_total')))}
{row(11, 'Witnesses', e(v(a,'witness')))}
{row(12, 'FIR contents', 'As per the attached written complaint dated ' + today.strftime('%d-%m-%Y') + '.')}
{row(13, 'Action taken', '', True)}
</table>
<div class="sig"><div>Signature of complainant</div><div>Signature of Officer-in-charge</div></div>
<div class="note">The official FIR is written and numbered by the police in their prescribed form. This sheet follows the same field order so the details can be copied across quickly.
You are entitled to a free copy of the FIR. If registration is refused, you may send the substance of the complaint in writing to the Superintendent/Deputy Commissioner of Police
(Section 173(4) BNSS), and a Magistrate can be approached. A Zero FIR can be lodged at any police station.</div></div>"""
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{p1}{p2}</body></html>"
