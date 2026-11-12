# -*- coding: utf-8 -*-
"""Plain-language explainer for FIRs, police notices, summons and legal notices (rule based, runs locally)."""
import re
import knowledge as K

LI = {"en": 0, "hi": 1, "kn": 2}

# ---------------------------------------------------------------- section knowledge
def _expand(spec):
    out = []
    for part in re.split(r"[,;]", spec):
        part = part.strip()
        m = re.match(r"^(\d{1,3}[A-Za-z]?)\s*-\s*(\d{1,3}[A-Za-z]?)", part)
        if m and m.group(1).isdigit() and m.group(2).isdigit():
            out += [str(n) for n in range(int(m.group(1)), int(m.group(2)) + 1)]
            continue
        m = re.match(r"^(\d{1,3}[A-Za-z]?)", part)
        if m:
            out.append(m.group(1))
    return out

BNS_MAP, IPC_MAP = {}, {}
for oid, o in K.OFFENCES.items():
    if o["bns"].strip() in ("-", ""):
        continue
    for s in _expand(re.sub(r"\([^)]*\)", lambda m: "" if not re.fullmatch(r"\(\d+\)|\([a-z]\)", m.group(0)) else m.group(0), o["bns"])):
        BNS_MAP.setdefault(s, oid)
    for s in _expand(o["ipc"]):
        IPC_MAP.setdefault(s, oid)

# (act, section): (name, plain, cognizable, bailable, punishment, equivalent)
E = {}
def add(act, sec, name, plain, cog="", bail="", pun="", eq=""):
    E[(act, sec)] = dict(name=name, plain=plain, cog=cog, bail=bail, pun=pun, eq=eq)

add("IPC","34","Common intention","Several people acted together with a shared plan, so each one is treated as responsible for the whole act.","","","Same as the main offence","BNS 3(5)")
add("IPC","109","Abetment","Helping, encouraging or instigating someone to commit an offence.","","","Same as the main offence","BNS 49")
add("IPC","120B","Criminal conspiracy","Two or more people agreeing to commit an offence.","","","Depends on the offence agreed","BNS 61(2)")
add("IPC","143","Unlawful assembly","Being part of a group of five or more gathered for an illegal purpose.","Non-cognizable","Bailable","Up to 6 months, or fine, or both","BNS 189(2)")
add("IPC","147","Rioting","Force or violence used by an unlawful assembly.","Cognizable","Bailable","Up to 2 years, or fine, or both","BNS 191(2)")
add("IPC","148","Rioting with a deadly weapon","Rioting while armed with a deadly weapon.","Cognizable","Bailable","Up to 3 years, or fine, or both","BNS 191(3)")
add("IPC","149","Common object of an unlawful assembly","Every member of an unlawful assembly is responsible for an offence done for the group's common aim.","","","Same as the offence committed","BNS 190")
add("IPC","153A","Promoting enmity between groups","Words or acts that spread hatred between religious, language or caste groups.","Cognizable","Non-bailable","Up to 3 years, or fine, or both","BNS 196")
add("IPC","182","False information to a public servant","Giving false information to a government official to make them misuse their power.","Non-cognizable","Bailable","Up to 6 months, or fine, or both","BNS 217")
add("IPC","188","Disobeying a public servant's order","Disobeying an order lawfully issued by a public servant.","Cognizable","Bailable","Up to 6 months, or fine, or both","BNS 223")
add("IPC","201","Destroying evidence","Making evidence of an offence disappear or giving false information to shield someone.","Depends on the main offence","Depends on the main offence","Depends on the main offence","BNS 238")
add("IPC","294","Obscene acts or songs in public","Obscene acts or words in a public place that annoy others.","Cognizable","Bailable","Up to 3 months, or fine, or both","BNS 296")
add("IPC","295A","Hurting religious feelings deliberately","Deliberate acts meant to outrage the religious feelings of a class of people.","Cognizable","Non-bailable","Up to 3 years, or fine, or both","BNS 299")
add("IPC","304","Culpable homicide not amounting to murder","Causing death without the intention required for murder.","Cognizable","Non-bailable","Up to life imprisonment, or up to 10 years, and fine","BNS 105")
add("IPC","306","Abetment of suicide","Pushing or instigating a person to take their own life.","Cognizable","Non-bailable","Up to 10 years and fine","BNS 108")
add("IPC","308","Attempt to commit culpable homicide","Trying to cause death in circumstances short of murder.","Cognizable","Non-bailable","Up to 3 years, or up to 7 years if hurt is caused","BNS 110")
add("IPC","337","Hurt by a rash or negligent act","Causing hurt by a careless act that endangers life or safety.","Cognizable","Bailable","Up to 6 months, or fine, or both","BNS 125(a)")
add("IPC","338","Grievous hurt by a rash or negligent act","Causing serious injury by a careless act.","Cognizable","Bailable","Up to 2 years, or fine, or both","BNS 125(b)")
add("IPC","411","Receiving stolen property","Dishonestly receiving or keeping property known to be stolen.","Cognizable","Non-bailable","Up to 3 years, or fine, or both","BNS 317(2)")
add("IPC","427","Mischief causing damage of ₹50 or more","Damaging someone's property.","Non-cognizable","Bailable","Up to 2 years, or fine, or both","BNS 324(4)")
add("IPC","452","House-trespass after preparing to hurt","Entering a house after preparing to cause hurt, assault or restrain someone.","Cognizable","Non-bailable","Up to 7 years and fine","BNS 333")
add("IPC","494","Marrying again while the first marriage subsists","Remarrying during the lifetime of a husband or wife.","Non-cognizable","Bailable","Up to 7 years and fine","BNS 82(1)")
add("IPC","353","Assault or force to stop a public servant","Using force against a public servant to stop them doing their duty.","Cognizable","Non-bailable","Up to 2 years, or fine, or both","BNS 132")
add("BNS","3(5)","Common intention","Several people acted together with a shared plan, so each one is treated as responsible for the whole act.","","","Same as the main offence","IPC 34")
add("BNS","49","Abetment","Helping, encouraging or instigating someone to commit an offence.","","","Same as the main offence","IPC 109")
add("BNS","61","Criminal conspiracy","Two or more people agreeing to commit an offence.","","","Depends on the offence agreed","IPC 120B")
add("BNS","108","Abetment of suicide","Pushing or instigating a person to take their own life.","Cognizable","Non-bailable","Up to 10 years and fine","IPC 306")
add("BNS","132","Assault or force to stop a public servant","Using force against a public servant to stop them doing their duty.","Cognizable","Non-bailable","Up to 2 years, or fine, or both","IPC 353")
add("BNS","190","Common object of an unlawful assembly","Every member of an unlawful assembly is responsible for an offence done for the group's common aim.","","","Same as the offence committed","IPC 149")
add("BNS","191","Rioting","Force or violence used by an unlawful assembly.","Cognizable","Bailable","Up to 2 years (3 if armed)","IPC 147/148")
add("BNS","317","Receiving stolen property","Dishonestly receiving or keeping property known to be stolen.","Cognizable","Non-bailable","Up to 3 years, or fine, or both","IPC 411")
add("BNS","333","House-trespass after preparing to hurt","Entering a house after preparing to cause hurt, assault or restrain someone.","Cognizable","Non-bailable","Up to 7 years and fine","IPC 452")
# procedure
add("CrPC","41A","Notice of appearance (police)","The police ask you to attend and cooperate instead of arresting you straight away. Obey it.","","","—","BNSS 35(3)")
add("BNSS","35","Notice of appearance / arrest without warrant","Section 35(3) lets the police send you a notice to appear instead of arresting you. Complying protects you from arrest unless the police record reasons.","","","—","CrPC 41A")
add("CrPC","154","Registering an FIR","The rule under which the police record information about a cognizable offence.","","","—","BNSS 173")
add("BNSS","173","Registering an FIR","The rule under which the police record information about a cognizable offence. The informant gets a free copy.","","","—","CrPC 154")
add("CrPC","160","Calling a witness to the station","Police can call a person for questioning; women, children under 15 and the elderly can be questioned at home.","","","—","BNSS 179")
add("BNSS","179","Calling a witness to the station","Police can call a person for questioning; women, children, and some others can be questioned at their home.","","","—","CrPC 160")
add("CrPC","161","Police questioning of witnesses","Police record statements of people who know the facts. Statements to police are not signed.","","","—","BNSS 180")
add("BNSS","180","Police questioning of witnesses","Police record statements of people who know the facts.","","","—","CrPC 161")
add("CrPC","164","Statement before a Magistrate","A statement recorded by a Magistrate, which carries more weight in court.","","","—","BNSS 183")
add("BNSS","183","Statement before a Magistrate","A statement recorded by a Magistrate, which carries more weight in court.","","","—","CrPC 164")
add("CrPC","173","Police final report (charge sheet)","The report police file in court after investigating.","","","—","BNSS 193")
add("BNSS","193","Police final report (charge sheet)","The report police file in court after investigating.","","","—","CrPC 173")
add("CrPC","438","Anticipatory bail","A request to the court for bail before you are arrested.","","","—","BNSS 482")
add("BNSS","482","Anticipatory bail","A request to the court for bail before you are arrested.","","","—","CrPC 438")
add("CrPC","482","High Court's inherent powers","Petition to the High Court, for example to quash a case.","","","—","BNSS 528")
add("BNSS","528","High Court's inherent powers","Petition to the High Court, for example to quash a case.","","","—","CrPC 482")
add("CrPC","144","Prohibitory order","An order restricting gatherings in an area.","","","—","BNSS 163")
add("BNSS","163","Prohibitory order","An order restricting gatherings in an area.","","","—","CrPC 144")
# other acts
add("IT Act","66","Computer related offences","Dishonestly doing acts on a computer or phone that are listed in section 43, such as hacking.","Cognizable","Bailable","Up to 3 years, or fine up to ₹5 lakh, or both")
add("IT Act","66C","Identity theft","Fraudulently using someone's password, signature or identity.","Cognizable","Bailable","Up to 3 years and fine up to ₹1 lakh")
add("IT Act","66D","Cheating by impersonation online","Cheating by pretending to be someone else using a computer or phone.","Cognizable","Bailable","Up to 3 years and fine up to ₹1 lakh")
add("IT Act","66E","Violation of privacy","Capturing or sharing private images of a person without consent.","Cognizable","Bailable","Up to 3 years or fine up to ₹2 lakh, or both")
add("IT Act","67","Publishing obscene material online","Publishing or sharing obscene material electronically.","Cognizable","Bailable","Up to 3 years and fine (first conviction)")
add("IT Act","67A","Sexually explicit material online","Publishing or sharing sexually explicit material electronically.","Cognizable","Non-bailable","Up to 5 years and fine (first conviction)")
add("NI Act","138","Cheque dishonour","A cheque given for a debt bounced for insufficient funds or similar reasons.","Non-cognizable","Bailable","Up to 2 years, or fine up to twice the cheque amount, or both")
add("MV Act","184","Dangerous driving","Driving at a speed or in a manner dangerous to the public.","Cognizable","Bailable","Up to 6 months or fine of ₹1,000–5,000")
add("MV Act","185","Drunk driving","Driving with alcohol above the legal limit.","Cognizable","Bailable","Up to 6 months or fine of ₹10,000, or both")
add("NDPS","20","Cannabis offences","Producing, possessing or selling cannabis.","Cognizable","Non-bailable (depends on quantity)","Depends on quantity")
add("NDPS","27","Consuming drugs","Consuming a narcotic or psychotropic substance.","Cognizable","Bailable","Up to 6 months, or fine, or both")
add("POCSO","4","Penetrative sexual assault on a child","A serious offence against a child under 18.","Cognizable","Non-bailable","At least 10 years, up to life")
add("POCSO","8","Sexual assault on a child","Sexual touching of a child with sexual intent.","Cognizable","Non-bailable","3 to 5 years and fine")
add("POCSO","12","Sexual harassment of a child","Sexual words, gestures or exposure directed at a child.","Cognizable","Non-bailable","Up to 3 years and fine")
add("Arms Act","25","Illegal arms","Possessing or carrying arms without a licence.","Cognizable","Non-bailable (varies)","1 to 7 years and fine")
add("Dowry Act","3","Giving or taking dowry","Demanding, giving or taking dowry.","Cognizable","Non-bailable","At least 5 years and fine of ₹15,000 or the dowry value")
add("Dowry Act","4","Demanding dowry","Asking for dowry directly or indirectly.","Cognizable","Non-bailable","6 months to 2 years and fine")
add("PC Act","7","Public servant taking a bribe","A government official taking undue advantage or bribe.","Cognizable","Non-bailable","3 to 7 years and fine")
add("DV Act","12","Domestic violence application","A woman can apply to a Magistrate for protection and other orders.","","","—")

ACTS = r"(?:I\.?P\.?C\.?|B\.?N\.?S\.?S\.?|B\.?N\.?S\.?|Cr\.?\s?P\.?C\.?|I\.?T\.?\s?Act|N\.?I\.?\s?Act|M\.?V\.?\s?Act|NDPS|POCSO|Arms\s+Act|Dowry(?:\s+Prohibition)?\s+Act|P\.?C\.?\s?Act|D\.?V\.?\s?Act)"
def _act_norm(a):
    if not a: return ""
    u = re.sub(r"[\s.]", "", a).upper()
    if u.startswith("BNSS"): return "BNSS"
    if u.startswith("BNS"): return "BNS"
    if u.startswith("IPC"): return "IPC"
    if u.startswith("CRPC"): return "CrPC"
    if u.startswith("ITACT"): return "IT Act"
    if u.startswith("NIACT"): return "NI Act"
    if u.startswith("MVACT"): return "MV Act"
    if u.startswith("NDPS"): return "NDPS"
    if u.startswith("POCSO"): return "POCSO"
    if u.startswith("ARMS"): return "Arms Act"
    if u.startswith("DOWRY"): return "Dowry Act"
    if u.startswith("PCACT"): return "PC Act"
    if u.startswith("DVACT"): return "DV Act"
    return ""

NUM = r"\d{1,3}[A-Za-z]{0,2}(?:\s*\(\s*\w{1,3}\s*\)){0,3}"
SEP = r"(?:\s*(?:,|&|/|\band\b|\br/?w\b|\brw\b|\bread with\b|और|ಮತ್ತು)\s*)"
LEAD = r"(?:u/?\s?s\.?|under\s+(?:the\s+)?sections?|sections?|secs?\.?|s\.|§|धारा|ಕಲಂ|ಸೆಕ್ಷನ್|ಕಲಮ್)"
RE_SEC_FWD = re.compile(LEAD + r"\s*(" + NUM + r"(?:" + SEP + NUM + r")*)\s*(?:of\s+(?:the\s+)?)?(" + ACTS + r")?", re.I)
RE_SEC_REV = re.compile(r"\b(" + ACTS + r")\s*(?:sections?|u/?s\.?|s\.)?\s*[-:]?\s*(" + NUM + r"(?:" + SEP + NUM + r")*)", re.I)

RE_SEC_NUMACT = re.compile(r"\b(\d{1,3}[A-Za-z]{0,2}(?:\s*\(\s*\w{1,3}\s*\)){0,3})\s+(" + ACTS + r")(?![A-Za-z])", re.I)

def find_sections(text):
    hits = []
    for m in RE_SEC_NUMACT.finditer(text):
        hits.append((m.group(1), _act_norm(m.group(2))))
    for m in RE_SEC_FWD.finditer(text):
        hits.append((m.group(1), _act_norm(m.group(2))))
    for m in RE_SEC_REV.finditer(text):
        hits.append((m.group(2), _act_norm(m.group(1))))
    low = text.lower()
    default = ""
    if "bharatiya nyaya" in low or re.search(r"\bbns\b", low): default = "BNS"
    elif "indian penal" in low or re.search(r"\bipc\b", low): default = "IPC"
    seen, out = set(), []
    for nums, act in hits:
        for n in re.split(SEP, nums):
            n = re.sub(r"\s+", "", n or "")
            if not n or not re.match(r"^\d", n): continue
            a = act or default
            key = (a, n)
            if key in seen: continue
            seen.add(key); out.append(key)
    return out

def describe_section(act, num, lang):
    i = LI[lang]
    base = re.match(r"^(\d+[A-Za-z]{0,2})", num).group(1)
    full_nobracket = base
    ent = E.get((act, num)) or E.get((act, base))
    res = dict(act=act or "", section=num, known=False)
    if ent:
        res.update(known=True, name=ent["name"], plain=ent["plain"], cog=ent["cog"], bail=ent["bail"], pun=ent["pun"], eq=ent["eq"], lang_ok=(lang == "en"))
        return res
    oid = None
    if act in ("BNS", ""): oid = BNS_MAP.get(base)
    if oid is None and act in ("IPC", ""): oid = IPC_MAP.get(base)
    if oid is None and act == "": oid = BNS_MAP.get(base) or IPC_MAP.get(base)
    if oid and act in ("BNS", "IPC", ""):
        o = K.OFFENCES[oid]
        cog = o["cog"]; bail = ""
        res.update(known=True, name=o["name"][i], plain=o["sum"][i], cog=cog, bail="", pun=o["pun"], offence=oid, lang_ok=True,
                   eq=("IPC " + o["ipc"]) if act == "BNS" else ("BNS " + o["bns"]) if act == "IPC" else "")
        if not act: res["act"] = "BNS/IPC"
    return res

# ---------------------------------------------------------------- field extraction
DATE = r"(\d{1,2}[\-/.]\d{1,2}[\-/.]\d{2,4}|\d{1,2}(?:st|nd|rd|th)?\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?,?\s+\d{2,4}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2},?\s+\d{4})"
TIME = r"(\d{1,2}[:.]\d{2}\s*(?:hrs?|hours|am|pm|a\.m\.|p\.m\.)?)"
def _first(rx, text, flags=re.I, grp=1, maxlen=110):
    m = re.search(rx, text, flags)
    if not m: return ""
    v = re.sub(r"\s+", " ", m.group(grp)).strip(" :-.,")
    return v[:maxlen]

LABELS = {
 "en": dict(fir_no="FIR / crime number", ps="Police station", district="District", occ="Date of the incident", rep="Date reported / issued", place="Place of incident", comp="Complainant", acc="Accused / person named", appear="Date and place to appear", deadline="Time limit", amount="Amount mentioned", court="Court", case="Case number", cheque="Cheque number", advocate="Sent by (advocate)"),
 "hi": dict(fir_no="FIR / अपराध संख्या", ps="थाना", district="ज़िला", occ="घटना की तारीख़", rep="रिपोर्ट / जारी होने की तारीख़", place="घटना का स्थान", comp="शिकायतकर्ता", acc="आरोपी / नामित व्यक्ति", appear="उपस्थित होने की तारीख़ और स्थान", deadline="समय सीमा", amount="उल्लिखित राशि", court="न्यायालय", case="मामला संख्या", cheque="चेक संख्या", advocate="भेजने वाले (अधिवक्ता)"),
 "kn": dict(fir_no="ಎಫ್‌ಐಆರ್ / ಅಪರಾಧ ಸಂಖ್ಯೆ", ps="ಪೊಲೀಸ್ ಠಾಣೆ", district="ಜಿಲ್ಲೆ", occ="ಘಟನೆಯ ದಿನಾಂಕ", rep="ವರದಿ / ಜಾರಿ ದಿನಾಂಕ", place="ಘಟನೆ ನಡೆದ ಸ್ಥಳ", comp="ದೂರುದಾರ", acc="ಆರೋಪಿ / ಹೆಸರಿಸಿದ ವ್ಯಕ್ತಿ", appear="ಹಾಜರಾಗುವ ದಿನಾಂಕ ಮತ್ತು ಸ್ಥಳ", deadline="ಕಾಲಮಿತಿ", amount="ಉಲ್ಲೇಖಿತ ಮೊತ್ತ", court="ನ್ಯಾಯಾಲಯ", case="ಪ್ರಕರಣ ಸಂಖ್ಯೆ", cheque="ಚೆಕ್ ಸಂಖ್ಯೆ", advocate="ಕಳುಹಿಸಿದವರು (ವಕೀಲ)"),
}

def extract_fields(text):
    f = {}
    f["fir_no"] = _first(r"(?:F\.?I\.?R\.?|Crime|Cr\.?)\s*(?:No\.?|Number|#|ಸಂಖ್ಯೆ)\s*[:.\-]?\s*([\w/\-]{2,30})", text) or _first(r"(?:एफ\.?आई\.?आर\.?|ಎಫ್‌?ಐ?ಆರ್)\s*(?:संख्या|ಸಂಖ್ಯೆ|नं\.?)?\s*[:.\-]?\s*([\w/\-]{2,30})", text)
    f["ps"] = ""
    f["ps"] = _first(r"(?:Police\s*Station|P\.?\s?S\.?)\s*[:.\-]?\s*([A-Za-z][A-Za-z .]{2,40}?)(?=\s{2,}|\n|,|\bDist|\bDistrict|\bFIR|\bYear|\bDate|\bU/s|\bunder|$)", text)
    f["district"] = _first(r"Dist(?:rict)?\.?\s*[:.\-]\s*([A-Za-z][A-Za-z .]{2,30}?)(?=\s{2,}|\n|,|$)", text)
    f["occ"] = _first(r"Date\s*(?:&|and)?\s*(?:Time\s*)?of\s*(?:Occurrence|Offence|Incident)\s*[:.\-]?\s*" + DATE + r"(?:[,\s]+(?:at\s+)?" + TIME + ")?", text, grp=0, maxlen=60)
    if f["occ"]: f["occ"] = re.sub(r"(?i)^Date.*?[:.\-]\s*", "", f["occ"])
    f["rep"] = _first(r"Date\s*(?:&|and)?\s*(?:Time\s*)?of\s*(?:Report(?:ing)?|Information|Registration)\s*[:.\-]?\s*" + DATE + r"(?:[,\s]+(?:at\s+)?" + TIME + ")?", text, grp=0, maxlen=60)
    if f["rep"]: f["rep"] = re.sub(r"(?i)^Date.*?[:.\-]\s*", "", f["rep"])
    if not f["rep"]:
        f["rep"] = _first(r"(?:^|\n)\s*Date\s*[:.\-]\s*" + DATE, text)
    f["place"] = _first(r"(?:Place\s*of\s*(?:Occurrence|Offence|Incident))\s*[:.\-]\s*(.+)", text)
    f["comp"] = _first(r"(?:Complainant|Informant)(?:'s)?\s*(?:Name)?\s*[:.\-]\s*(.+)", text)
    f["acc"] = _first(r"(?:Accused|Suspect)s?(?:\s*Name)?\s*[:.\-]\s*(.+)", text)
    am = re.search(r"(?:appear|attend|present\s+yourself)[^\n]{0,220}?\b(?:on|dated)\s+" + DATE + r"(?:\s*(?:at|by|@)\s*" + TIME + r")?", text, re.I)
    if am:
        f["appear"] = am.group(1) + (" at " + am.group(2) if am.group(2) else "")
        pm = re.search(r"([A-Z][A-Za-z ]{2,30}\s+Police\s+Station)", text, re.I)
        if pm: f["appear"] += ", " + re.sub(r"\s+", " ", pm.group(1)).title()
    if "ps" not in f or not f.get("ps"):
        pm = re.search(r"([A-Za-z]{3,20}(?: [A-Za-z]{3,20})?)\s+Police\s+Station", text)
        if pm: f["ps"] = pm.group(1).title()
    f["deadline"] = _first(r"within\s+(\d+\s*(?:\(\w+\)\s*)?(?:days|day|months|weeks))", text)
    f["amount"] = _first(r"((?:Rs\.?|₹|INR)\s*[\d,]+(?:\.\d+)?(?:\s*/-)?)", text, maxlen=40)
    f["court"] = _first(r"((?:Hon'?ble\s+)?(?:Court of|Chief Judicial|Metropolitan|Additional|Principal|Civil|District|Sessions|Judicial)[A-Za-z ,.'&()]{3,70}Court[A-Za-z ,.]{0,30})", text)
    f["case"] = _first(r"(?:C\.?C\.?|P\.?C\.?R\.?|Case|Crl\.?\s*Misc\.?|S\.?C\.?|O\.?S\.?)\s*(?:No\.?|Number)\s*[:.\-]?\s*([\w/\-. ]{2,30})", text)
    f["cheque"] = _first(r"cheque\s*(?:no\.?|number)\s*[:.\-]?\s*(\d{4,10})", text)
    f["advocate"] = _first(r"(?:Advocate|Counsel)\s*(?:for\s+[A-Za-z .]+)?\s*[:.\-]\s*([A-Za-z][A-Za-z .]{3,50})", text)
    return {k: v for k, v in f.items() if v}

# ---------------------------------------------------------------- document type
KW = {
 "fir": [r"first information report", r"\bf\.?i\.?r\.?\b", r"form\s*if\s*1", r"section\s*154", r"173\s*bnss", r"nature of information", r"informant", r"complainant", r"प्रथम सूचना", r"ಪ್ರಥಮ ಮಾಹಿತಿ", r"occurrence of offence", r"brief facts"],
 "police_notice": [r"notice\s+under\s+section\s*35", r"41\s*-?\s*a", r"35\s*\(\s*3\s*\)", r"investigating officer", r"appear before", r"kindly (?:appear|attend)", r"नोटिस", r"ನೋಟಿಸ್", r"ಹಾಜರಾಗ", r"police station", r"inquiry|enquiry"],
 "court_summons": [r"summons", r"hon'?ble\s+court", r"magistrate", r"you are hereby (?:summoned|directed)", r"appear before this court", r"\bc\.?c\.?\s*no", r"\bp\.?c\.?r\.?", r"समन", r"ಸಮನ್ಸ್", r"warrant"],
 "legal_notice": [r"legal notice", r"\badvocate\b", r"my client", r"under instructions", r"failing which", r"demand", r"civil and criminal", r"वकील", r"ವಕೀಲ", r"vacate", r"outstanding"],
 "cheque": [r"section\s*138", r"dishonou?r", r"cheque\s+(?:returned|bounced)", r"negotiable instruments", r"return memo", r"insufficient funds"],
}
def detect_type(text):
    low = text.lower(); score = {}
    for k, pats in KW.items():
        score[k] = sum(1 for p in pats if re.search(p, low))
    if score["cheque"] >= 2: return "cheque"
    # specific cues beat generic ones
    if re.search(r"notice\s+under\s+section\s*35|41\s*-?\s*a\b|35\s*\(\s*3\s*\)", low): return "police_notice"
    if re.search(r"first information report|form\s*if\s*1|प्रथम सूचना|ಪ್ರಥಮ ಮಾಹಿತಿ", low): return "fir"
    if re.search(r"summons|you are hereby summoned|ಸಮನ್ಸ್|समन", low) and score["court_summons"] >= 2: return "court_summons"
    best = max(score, key=lambda k: score[k])
    if score[best] < 2: return "other"
    return best

# ---------------------------------------------------------------- texts (en, hi, kn)
TYPES = {
 "fir": dict(
  label=("First Information Report (FIR)", "प्रथम सूचना रिपोर्ट (FIR)", "ಪ್ರಥಮ ಮಾಹಿತಿ ವರದಿ (ಎಫ್‌ಐಆರ್)"),
  head=("This is an FIR: the police's official record that a crime was reported to them.", "यह FIR है: पुलिस का आधिकारिक रिकॉर्ड कि उन्हें किसी अपराध की सूचना दी गई।", "ಇದು ಎಫ್‌ಐಆರ್: ಅಪರಾಧದ ಬಗ್ಗೆ ಪೊಲೀಸರಿಗೆ ಮಾಹಿತಿ ನೀಡಲಾಗಿದೆ ಎಂಬ ಅಧಿಕೃತ ದಾಖಲೆ."),
  means=(["An FIR does not mean anyone is guilty. It only records what was reported so the police can investigate.",
          "The sections listed are the offences the police think may apply. They can change after the investigation.",
          "If you are the complainant: your complaint is now on record, and you are entitled to a free copy.",
          "If you are named as the accused: you are not convicted. The police may call you for questioning, and you can take legal advice and apply for bail if needed."],
         ["FIR का मतलब यह नहीं कि कोई दोषी है। यह सिर्फ़ दर्ज करता है कि क्या बताया गया, ताकि पुलिस जाँच कर सके।",
          "सूचीबद्ध धाराएँ वे अपराध हैं जो पुलिस को लागू लगते हैं। जाँच के बाद ये बदल सकती हैं।",
          "यदि आप शिकायतकर्ता हैं: आपकी शिकायत अब रिकॉर्ड में है, और आपको इसकी मुफ़्त प्रति पाने का अधिकार है।",
          "यदि आपका नाम आरोपी के रूप में है: आप दोषी सिद्ध नहीं हैं। पुलिस पूछताछ के लिए बुला सकती है; आप कानूनी सलाह ले सकते हैं और ज़रूरत पड़ने पर ज़मानत के लिए आवेदन कर सकते हैं।"],
         ["ಎಫ್‌ಐಆರ್ ಎಂದರೆ ಯಾರೋ ತಪ್ಪಿತಸ್ಥರು ಎಂದಲ್ಲ. ಪೊಲೀಸರು ತನಿಖೆ ಮಾಡಲು ವರದಿಯಾದ ವಿಷಯವನ್ನು ಮಾತ್ರ ಇದು ದಾಖಲಿಸುತ್ತದೆ.",
          "ಪಟ್ಟಿ ಮಾಡಿದ ಸೆಕ್ಷನ್‌ಗಳು ಪೊಲೀಸರಿಗೆ ಅನ್ವಯವಾಗಬಹುದು ಎಂದು ಅನಿಸಿದ ಅಪರಾಧಗಳು. ತನಿಖೆಯ ನಂತರ ಇವು ಬದಲಾಗಬಹುದು.",
          "ನೀವು ದೂರುದಾರರಾಗಿದ್ದರೆ: ನಿಮ್ಮ ದೂರು ಈಗ ದಾಖಲೆಯಲ್ಲಿದೆ, ಮತ್ತು ಉಚಿತ ಪ್ರತಿ ಪಡೆಯಲು ನೀವು ಅರ್ಹರು.",
          "ನಿಮ್ಮ ಹೆಸರು ಆರೋಪಿಯಾಗಿ ಇದ್ದರೆ: ನೀವು ಅಪರಾಧಿ ಎಂದು ಸಾಬೀತಾಗಿಲ್ಲ. ಪೊಲೀಸರು ವಿಚಾರಣೆಗೆ ಕರೆಯಬಹುದು; ನೀವು ಕಾನೂನು ಸಲಹೆ ಪಡೆಯಬಹುದು ಮತ್ತು ಬೇಕಾದರೆ ಜಾಮೀನಿಗೆ ಅರ್ಜಿ ಹಾಕಬಹುದು."]),
  todo=([("Keep a copy safe and note the FIR number. You will need it for every follow-up.", ""),
         ("Check names, dates, place and sections for mistakes. Ask the police in writing to correct errors.", ""),
         ("If you are the complainant, note the Investigating Officer's name and number and follow up regularly.", ""),
         ("If you are named as the accused, speak to a lawyer before going to the station (free legal aid: 15100).", "important")],
        [("एक प्रति सुरक्षित रखें और FIR संख्या नोट करें। हर फ़ॉलो-अप में इसकी ज़रूरत होगी।", ""),
         ("नाम, तारीख़, स्थान और धाराओं में गलतियाँ जाँचें। गलती हो तो पुलिस से लिखित में सुधार माँगें।", ""),
         ("शिकायतकर्ता हैं तो जाँच अधिकारी का नाम और नंबर नोट करें और नियमित रूप से पूछते रहें।", ""),
         ("आरोपी के रूप में नाम है तो थाने जाने से पहले वकील से बात करें (निःशुल्क कानूनी सहायता: 15100)।", "important")],
        [("एक प्रति सुरक्षित रखें और FIR संख्या नोट करें। हर फ़ॉलो-अप में इसकी ज़रूरत होगी।", "")][:0] + [
         ("ಒಂದು ಪ್ರತಿಯನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಿ ಮತ್ತು ಎಫ್‌ಐಆರ್ ಸಂಖ್ಯೆ ಬರೆದಿಡಿ. ಪ್ರತಿ ಫಾಲೋ-ಅಪ್‌ಗೆ ಇದು ಬೇಕು.", ""),
         ("ಹೆಸರು, ದಿನಾಂಕ, ಸ್ಥಳ ಮತ್ತು ಸೆಕ್ಷನ್‌ಗಳಲ್ಲಿ ತಪ್ಪುಗಳಿವೆಯೇ ನೋಡಿ. ತಪ್ಪಿದ್ದರೆ ಪೊಲೀಸರಿಗೆ ಲಿಖಿತವಾಗಿ ಸರಿಪಡಿಸಲು ಕೇಳಿ.", ""),
         ("ದೂರುದಾರರಾಗಿದ್ದರೆ ತನಿಖಾಧಿಕಾರಿಯ ಹೆಸರು ಮತ್ತು ಸಂಖ್ಯೆ ಬರೆದಿಟ್ಟು ನಿಯಮಿತವಾಗಿ ವಿಚಾರಿಸಿ.", ""),
         ("ಆರೋಪಿಯಾಗಿ ಹೆಸರಿದ್ದರೆ ಠಾಣೆಗೆ ಹೋಗುವ ಮೊದಲು ವಕೀಲರೊಂದಿಗೆ ಮಾತನಾಡಿ (ಉಚಿತ ಕಾನೂನು ನೆರವು: 15100).", "important")]),
  rights=(["The complainant gets a free copy of the FIR (BNSS s.173).", "An arrested person must be told why, can meet a lawyer, and must be produced before a Magistrate within 24 hours."],
          ["शिकायतकर्ता को FIR की मुफ़्त प्रति मिलती है (BNSS धारा 173)।", "गिरफ़्तार व्यक्ति को कारण बताना ज़रूरी है, वह वकील से मिल सकता है, और 24 घंटे में मजिस्ट्रेट के सामने पेश करना होता है।"],
          ["ದೂರುದಾರರಿಗೆ ಎಫ್‌ಐಆರ್‌ನ ಉಚಿತ ಪ್ರತಿ ಸಿಗುತ್ತದೆ (BNSS ಸೆಕ್ಷನ್ 173).", "ಬಂಧಿತ ವ್ಯಕ್ತಿಗೆ ಕಾರಣ ತಿಳಿಸಬೇಕು, ವಕೀಲರನ್ನು ಭೇಟಿಯಾಗಬಹುದು, ಮತ್ತು 24 ಗಂಟೆಗಳಲ್ಲಿ ಮ್ಯಾಜಿಸ್ಟ್ರೇಟ್ ಮುಂದೆ ಹಾಜರುಪಡಿಸಬೇಕು."])),
 "police_notice": dict(
  label=("Police notice to appear", "पुलिस का उपस्थिति नोटिस", "ಹಾಜರಾಗಲು ಪೊಲೀಸ್ ನೋಟಿಸ್"),
  head=("This is a police notice asking you to appear or cooperate with an investigation.", "यह पुलिस का नोटिस है जिसमें आपसे जाँच में उपस्थित होने या सहयोग करने को कहा गया है।", "ಇದು ತನಿಖೆಯಲ್ಲಿ ಹಾಜರಾಗಲು ಅಥವಾ ಸಹಕರಿಸಲು ಕೇಳುವ ಪೊಲೀಸ್ ನೋಟಿಸ್."),
  means=(["A notice under BNSS s.35(3) (earlier CrPC s.41A) is usually sent when the offence carries less than 7 years: the police ask you to attend instead of arresting you straight away.",
          "It is not an arrest and not a conviction.",
          "If you obey the notice and keep cooperating, you generally cannot be arrested for the offence named in it, unless the police record their reasons."],
         ["BNSS धारा 35(3) (पहले CrPC 41A) का नोटिस आमतौर पर तब भेजा जाता है जब अपराध की सज़ा 7 साल से कम हो: पुलिस सीधे गिरफ़्तार करने के बजाय आपको बुलाती है।",
          "यह गिरफ़्तारी नहीं है और दोषसिद्धि भी नहीं।",
          "यदि आप नोटिस का पालन करते हैं और सहयोग करते रहते हैं, तो आम तौर पर उस अपराध में आपको गिरफ़्तार नहीं किया जा सकता, जब तक पुलिस कारण दर्ज न करे।"],
         ["BNSS ಸೆಕ್ಷನ್ 35(3) (ಹಿಂದೆ CrPC 41A) ಅಡಿಯ ನೋಟಿಸ್ ಸಾಮಾನ್ಯವಾಗಿ ಅಪರಾಧಕ್ಕೆ 7 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ಶಿಕ್ಷೆ ಇದ್ದಾಗ ಕಳುಹಿಸಲಾಗುತ್ತದೆ: ನೇರವಾಗಿ ಬಂಧಿಸುವ ಬದಲು ಹಾಜರಾಗಲು ಹೇಳುತ್ತಾರೆ.",
          "ಇದು ಬಂಧನವಲ್ಲ, ಶಿಕ್ಷೆಯೂ ಅಲ್ಲ.",
          "ನೋಟಿಸ್ ಪಾಲಿಸಿ ಸಹಕರಿಸುತ್ತಿದ್ದರೆ, ಪೊಲೀಸರು ಕಾರಣ ದಾಖಲಿಸದ ಹೊರತು ಅದರಲ್ಲಿನ ಅಪರಾಧಕ್ಕೆ ನಿಮ್ಮನ್ನು ಬಂಧಿಸುವಂತಿಲ್ಲ."]),
  todo=([("Note the date, time and place you must attend, and attend on time.", "urgent"),
         ("Carry this notice and a photo ID. You may take a lawyer along.", ""),
         ("If you cannot come on that date, write to the officer in advance and ask for another date.", ""),
         ("Do not ignore it: not complying can lead to arrest.", "important")],
        [("उपस्थित होने की तारीख़, समय और स्थान नोट करें और समय पर पहुँचें।", "urgent"),
         ("यह नोटिस और फ़ोटो पहचान पत्र साथ रखें। आप वकील को साथ ले जा सकते हैं।", ""),
         ("उस तारीख़ को न आ सकें तो अधिकारी को पहले लिखकर दूसरी तारीख़ माँगें।", ""),
         ("इसे नज़रअंदाज़ न करें: पालन न करने पर गिरफ़्तारी हो सकती है।", "important")],
        [("ಹಾಜರಾಗಬೇಕಾದ ದಿನಾಂಕ, ಸಮಯ ಮತ್ತು ಸ್ಥಳ ಬರೆದಿಟ್ಟು ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿ ಹೋಗಿ.", "urgent"),
         ("ಈ ನೋಟಿಸ್ ಮತ್ತು ಫೋಟೋ ಗುರುತಿನ ಚೀಟಿ ಜೊತೆಗಿರಲಿ. ವಕೀಲರನ್ನು ಜೊತೆಗೆ ಕರೆದೊಯ್ಯಬಹುದು.", ""),
         ("ಆ ದಿನ ಬರಲಾಗದಿದ್ದರೆ ಮೊದಲೇ ಅಧಿಕಾರಿಗೆ ಬರೆದು ಬೇರೆ ದಿನಾಂಕ ಕೇಳಿ.", ""),
         ("ನಿರ್ಲಕ್ಷಿಸಬೇಡಿ: ಪಾಲಿಸದಿದ್ದರೆ ಬಂಧನವಾಗಬಹುದು.", "important")]),
  rights=(["You may take legal advice before attending (free legal aid: 15100).", "Do not sign anything you have not read or do not understand."],
          ["उपस्थित होने से पहले आप कानूनी सलाह ले सकते हैं (निःशुल्क सहायता: 15100)।", "जो पढ़ा या समझा नहीं हो उस पर हस्ताक्षर न करें।"],
          ["ಹಾಜರಾಗುವ ಮೊದಲು ಕಾನೂನು ಸಲಹೆ ಪಡೆಯಬಹುದು (ಉಚಿತ ನೆರವು: 15100).", "ನೀವು ಓದದ ಅಥವಾ ಅರ್ಥವಾಗದ ಯಾವುದಕ್ಕೂ ಸಹಿ ಹಾಕಬೇಡಿ."])),
 "court_summons": dict(
  label=("Court summons", "न्यायालय का समन", "ನ್ಯಾಯಾಲಯದ ಸಮನ್ಸ್"),
  head=("This is a court summons: an order to appear before a court on a given date.", "यह न्यायालय का समन है: किसी तारीख़ को अदालत में पेश होने का आदेश।", "ಇದು ನ್ಯಾಯಾಲಯದ ಸಮನ್ಸ್: ನಿರ್ದಿಷ್ಟ ದಿನಾಂಕದಂದು ನ್ಯಾಯಾಲಯದ ಮುಂದೆ ಹಾಜರಾಗಲು ಆದೇಶ."),
  means=(["A summons is not a finding of guilt. It tells you a case exists and when to appear.", "Missing the date can lead the court to issue a warrant, which is an order to arrest you."],
         ["समन दोषसिद्धि नहीं है। यह बताता है कि मामला है और कब पेश होना है।", "तारीख़ चूकने पर अदालत वारंट जारी कर सकती है, यानी गिरफ़्तारी का आदेश।"],
         ["ಸಮನ್ಸ್ ಅಪರಾಧ ಸಾಬೀತಾಗಿದೆ ಎಂದಲ್ಲ. ಪ್ರಕರಣವಿದೆ ಮತ್ತು ಯಾವಾಗ ಹಾಜರಾಗಬೇಕು ಎಂದು ಹೇಳುತ್ತದೆ.", "ದಿನಾಂಕ ತಪ್ಪಿದರೆ ನ್ಯಾಯಾಲಯ ವಾರೆಂಟ್ ಅಂದರೆ ಬಂಧನದ ಆದೇಶ ನೀಡಬಹುದು."]),
  todo=([("Note the court, case number, and the date and time of the hearing.", "urgent"),
         ("Engage a lawyer, or ask the District Legal Services Authority for free legal aid (15100), before the date.", "important"),
         ("Bring ID and every paper related to the matter.", "")],
        [("न्यायालय, मामला संख्या और सुनवाई की तारीख़ व समय नोट करें।", "urgent"),
         ("तारीख़ से पहले वकील करें, या ज़िला विधिक सेवा प्राधिकरण से निःशुल्क सहायता माँगें (15100)।", "important"),
         ("पहचान पत्र और मामले से जुड़े सभी कागज़ साथ लाएँ।", "")],
        [("ನ್ಯಾಯಾಲಯ, ಪ್ರಕರಣ ಸಂಖ್ಯೆ ಮತ್ತು ವಿಚಾರಣೆಯ ದಿನಾಂಕ, ಸಮಯ ಬರೆದಿಡಿ.", "urgent"),
         ("ದಿನಾಂಕದ ಮೊದಲು ವಕೀಲರನ್ನು ನೇಮಿಸಿ, ಅಥವಾ ಜಿಲ್ಲಾ ಕಾನೂನು ಸೇವಾ ಪ್ರಾಧಿಕಾರದಿಂದ ಉಚಿತ ನೆರವು ಕೇಳಿ (15100).", "important"),
         ("ಗುರುತಿನ ಚೀಟಿ ಮತ್ತು ವಿಷಯಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಎಲ್ಲ ಕಾಗದಗಳನ್ನು ತನ್ನಿ.", "")]),
  rights=(["You have the right to be heard and to be defended by a lawyer.", "If you cannot afford one, the court can arrange a lawyer for you free of cost."],
          ["आपको सुने जाने और वकील से बचाव कराने का अधिकार है।", "वकील का खर्च न उठा सकें तो अदालत निःशुल्क वकील दिला सकती है।"],
          ["ನಿಮ್ಮ ಮಾತು ಕೇಳಿಸಿಕೊಳ್ಳುವ ಮತ್ತು ವಕೀಲರಿಂದ ರಕ್ಷಣೆ ಪಡೆಯುವ ಹಕ್ಕು ನಿಮಗಿದೆ.", "ವಕೀಲರ ಖರ್ಚು ಭರಿಸಲಾಗದಿದ್ದರೆ ನ್ಯಾಯಾಲಯ ಉಚಿತವಾಗಿ ವಕೀಲರನ್ನು ಒದಗಿಸಬಹುದು."])),
 "legal_notice": dict(
  label=("Legal notice", "कानूनी नोटिस", "ಕಾನೂನು ನೋಟಿಸ್"),
  head=("This is a legal notice: a formal letter, usually from a lawyer, demanding that you do something within a time limit.", "यह कानूनी नोटिस है: आमतौर पर वकील की ओर से भेजा औपचारिक पत्र, जिसमें समय सीमा में कुछ करने की माँग की गई है।", "ಇದು ಕಾನೂನು ನೋಟಿಸ್: ಸಾಮಾನ್ಯವಾಗಿ ವಕೀಲರು ಕಳುಹಿಸುವ ಔಪಚಾರಿಕ ಪತ್ರ, ಕಾಲಮಿತಿಯೊಳಗೆ ಏನನ್ನಾದರೂ ಮಾಡಲು ಕೇಳುತ್ತದೆ."),
  means=(["A legal notice is not a court order. It is a warning that the sender may go to court if you do not comply.", "Ignoring it can hurt you later, because your silence may be used against you."],
         ["कानूनी नोटिस अदालत का आदेश नहीं है। यह चेतावनी है कि पालन न करने पर भेजने वाला अदालत जा सकता है।", "इसे नज़रअंदाज़ करना आगे नुकसानदेह हो सकता है, क्योंकि आपकी चुप्पी आपके विरुद्ध इस्तेमाल हो सकती है।"],
         ["ಕಾನೂನು ನೋಟಿಸ್ ನ್ಯಾಯಾಲಯದ ಆದೇಶವಲ್ಲ. ನೀವು ಪಾಲಿಸದಿದ್ದರೆ ಕಳುಹಿಸಿದವರು ನ್ಯಾಯಾಲಯಕ್ಕೆ ಹೋಗಬಹುದು ಎಂಬ ಎಚ್ಚರಿಕೆ ಇದು.", "ನಿರ್ಲಕ್ಷಿಸಿದರೆ ಮುಂದೆ ತೊಂದರೆಯಾಗಬಹುದು, ನಿಮ್ಮ ಮೌನವನ್ನು ನಿಮ್ಮ ವಿರುದ್ಧ ಬಳಸಬಹುದು."]),
  todo=([("Note the deadline in the notice (often 15 or 30 days).", "urgent"),
         ("Do not ignore it. Reply in writing, preferably through a lawyer, within the deadline.", "important"),
         ("Collect proof: receipts, messages, agreements, bank statements.", ""),
         ("Keep the envelope and postal receipt. The date of delivery matters.", "")],
        [("नोटिस में दी गई समय सीमा (अक्सर 15 या 30 दिन) नोट करें।", "urgent"),
         ("नज़रअंदाज़ न करें। समय सीमा के भीतर, बेहतर हो वकील के ज़रिए, लिखित जवाब दें।", "important"),
         ("सबूत जमा करें: रसीदें, संदेश, समझौते, बैंक विवरण।", ""),
         ("लिफ़ाफ़ा और डाक रसीद रखें। मिलने की तारीख़ मायने रखती है।", "")],
        [("ನೋಟಿಸ್‌ನಲ್ಲಿನ ಗಡುವನ್ನು (ಸಾಮಾನ್ಯವಾಗಿ 15 ಅಥವಾ 30 ದಿನ) ಬರೆದಿಡಿ.", "urgent"),
         ("ನಿರ್ಲಕ್ಷಿಸಬೇಡಿ. ಗಡುವಿನೊಳಗೆ, ಸಾಧ್ಯವಾದರೆ ವಕೀಲರ ಮೂಲಕ, ಲಿಖಿತ ಉತ್ತರ ನೀಡಿ.", "important"),
         ("ಸಾಕ್ಷ್ಯ ಸಂಗ್ರಹಿಸಿ: ರಸೀದಿಗಳು, ಸಂದೇಶಗಳು, ಒಪ್ಪಂದಗಳು, ಬ್ಯಾಂಕ್ ವಿವರಗಳು.", ""),
         ("ಲಕೋಟೆ ಮತ್ತು ಅಂಚೆ ರಸೀದಿ ಇಟ್ಟುಕೊಳ್ಳಿ. ತಲುಪಿದ ದಿನಾಂಕ ಮುಖ್ಯ.", "")]),
  rights=(["You can deny wrong claims in your reply and explain your side.", "Free legal advice is available through legal services authorities (15100)."],
          ["आप जवाब में गलत दावों से इनकार कर सकते हैं और अपना पक्ष रख सकते हैं।", "विधिक सेवा प्राधिकरणों से निःशुल्क कानूनी सलाह उपलब्ध है (15100)।"],
          ["ನಿಮ್ಮ ಉತ್ತರದಲ್ಲಿ ತಪ್ಪು ಹೇಳಿಕೆಗಳನ್ನು ನಿರಾಕರಿಸಿ ನಿಮ್ಮ ಪರವಾಗಿ ವಿವರಿಸಬಹುದು.", "ಕಾನೂನು ಸೇವಾ ಪ್ರಾಧಿಕಾರಗಳಿಂದ ಉಚಿತ ಕಾನೂನು ಸಲಹೆ ಲಭ್ಯ (15100)."])),
 "cheque": dict(
  label=("Cheque bounce notice (Section 138)", "चेक बाउंस नोटिस (धारा 138)", "ಚೆಕ್ ಬೌನ್ಸ್ ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 138)"),
  head=("This is about a bounced cheque. Under Section 138 of the Negotiable Instruments Act, it can become a criminal case.", "यह बाउंस हुए चेक के बारे में है। परक्राम्य लिखत अधिनियम की धारा 138 के तहत यह आपराधिक मामला बन सकता है।", "ಇದು ಬೌನ್ಸ್ ಆದ ಚೆಕ್ ಬಗ್ಗೆ. ನೆಗೋಷಿಯಬಲ್ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟ್ಸ್ ಕಾಯ್ದೆಯ ಸೆಕ್ಷನ್ 138ರ ಅಡಿಯಲ್ಲಿ ಇದು ಕ್ರಿಮಿನಲ್ ಪ್ರಕರಣವಾಗಬಹುದು."),
  means=(["The person who issued the cheque normally gets 15 days after receiving the demand notice to pay.", "If the money is paid within those 15 days, the Section 138 case generally cannot go ahead.", "If you do not pay or reply, the sender can file a complaint in court."],
         ["चेक जारी करने वाले को माँग-नोटिस मिलने के बाद आम तौर पर भुगतान के लिए 15 दिन मिलते हैं।", "उन 15 दिनों में भुगतान कर दें तो धारा 138 का मामला आम तौर पर आगे नहीं बढ़ सकता।", "भुगतान या जवाब न देने पर भेजने वाला अदालत में शिकायत दर्ज कर सकता है।"],
         ["ಚೆಕ್ ನೀಡಿದವರಿಗೆ ಬೇಡಿಕೆ ನೋಟಿಸ್ ಸಿಕ್ಕ ನಂತರ ಸಾಮಾನ್ಯವಾಗಿ ಪಾವತಿಸಲು 15 ದಿನ ಸಿಗುತ್ತದೆ.", "ಆ 15 ದಿನಗಳಲ್ಲಿ ಹಣ ಪಾವತಿಸಿದರೆ ಸೆಕ್ಷನ್ 138 ಪ್ರಕರಣ ಸಾಮಾನ್ಯವಾಗಿ ಮುಂದುವರಿಯುವುದಿಲ್ಲ.", "ಪಾವತಿಸದಿದ್ದರೆ ಅಥವಾ ಉತ್ತರಿಸದಿದ್ದರೆ ಕಳುಹಿಸಿದವರು ನ್ಯಾಯಾಲಯದಲ್ಲಿ ದೂರು ಹಾಕಬಹುದು."]),
  todo=([("Count 15 days from the day you received the notice.", "urgent"),
         ("If the debt is genuine, pay and keep proof. If it is wrong, reply in writing with reasons, preferably through a lawyer.", "important"),
         ("Keep the cheque details, the bank's return memo and all related messages.", "")],
        [("नोटिस मिलने के दिन से 15 दिन गिनें।", "urgent"),
         ("कर्ज़ सही है तो भुगतान करें और सबूत रखें। गलत है तो कारण सहित लिखित जवाब दें, बेहतर हो वकील के ज़रिए।", "important"),
         ("चेक का विवरण, बैंक का रिटर्न मेमो और सभी संबंधित संदेश रखें।", "")],
        [("ನೋಟಿಸ್ ಸಿಕ್ಕ ದಿನದಿಂದ 15 ದಿನ ಲೆಕ್ಕ ಹಾಕಿ.", "urgent"),
         ("ಸಾಲ ನಿಜವಾದರೆ ಪಾವತಿಸಿ ಮತ್ತು ಸಾಕ್ಷ್ಯ ಇಟ್ಟುಕೊಳ್ಳಿ. ತಪ್ಪಾಗಿದ್ದರೆ ಕಾರಣ ಸಹಿತ ಲಿಖಿತ ಉತ್ತರ ನೀಡಿ, ಸಾಧ್ಯವಾದರೆ ವಕೀಲರ ಮೂಲಕ.", "important"),
         ("ಚೆಕ್ ವಿವರ, ಬ್ಯಾಂಕ್‌ನ ರಿಟರ್ನ್ ಮೆಮೊ ಮತ್ತು ಸಂಬಂಧಿತ ಸಂದೇಶಗಳನ್ನು ಇಟ್ಟುಕೊಳ್ಳಿ.", "")]),
  rights=(["You can dispute the claim in your reply.", "If a complaint is filed in court you will get a summons and can defend the case."],
          ["आप अपने जवाब में दावे का विरोध कर सकते हैं।", "अदालत में शिकायत होने पर आपको समन मिलेगा और आप मामले में बचाव कर सकते हैं।"],
          ["ನಿಮ್ಮ ಉತ್ತರದಲ್ಲಿ ಹೇಳಿಕೆಯನ್ನು ವಿರೋಧಿಸಬಹುದು.", "ನ್ಯಾಯಾಲಯದಲ್ಲಿ ದೂರು ದಾಖಲಾದರೆ ಸಮನ್ಸ್ ಬರುತ್ತದೆ ಮತ್ತು ನೀವು ಪ್ರಕರಣದಲ್ಲಿ ವಾದಿಸಬಹುದು."])),
 "other": dict(
  label=("Legal or police document", "कानूनी या पुलिस दस्तावेज़", "ಕಾನೂನು ಅಥವಾ ಪೊಲೀಸ್ ದಾಖಲೆ"),
  head=("We could not tell exactly what kind of document this is, but here is what we found in it.", "हम ठीक से नहीं पहचान सके कि यह किस प्रकार का दस्तावेज़ है, पर इसमें जो मिला वह यह है।", "ಇದು ಯಾವ ರೀತಿಯ ದಾಖಲೆ ಎಂದು ನಿಖರವಾಗಿ ಗುರುತಿಸಲಾಗಲಿಲ್ಲ, ಆದರೆ ಇದರಲ್ಲಿ ಸಿಕ್ಕಿದ್ದು ಇಲ್ಲಿದೆ."),
  means=(["If it mentions a date to appear or a deadline, treat that as urgent.", "Sections of law listed in it are explained below where we recognise them."],
         ["यदि इसमें उपस्थित होने की तारीख़ या समय सीमा है, तो उसे तुरंत ज़रूरी मानें।", "इसमें दी गई कानून की धाराएँ जहाँ पहचानी जा सकीं, नीचे समझाई गई हैं।"],
         ["ಹಾಜರಾಗುವ ದಿನಾಂಕ ಅಥವಾ ಗಡುವು ಇದ್ದರೆ ಅದನ್ನು ತುರ್ತು ಎಂದು ಪರಿಗಣಿಸಿ.", "ಇದರಲ್ಲಿನ ಕಾನೂನು ಸೆಕ್ಷನ್‌ಗಳನ್ನು ಗುರುತಿಸಿದಲ್ಲಿ ಕೆಳಗೆ ವಿವರಿಸಲಾಗಿದೆ."]),
  todo=([("Look for dates, deadlines and places to attend, and note them.", "urgent"),
         ("Show it to a lawyer or a legal aid office (15100) if you are unsure.", "")],
        [("तारीख़ें, समय सीमाएँ और उपस्थित होने के स्थान खोजकर नोट करें।", "urgent"),
         ("यकीन न हो तो वकील या विधिक सहायता कार्यालय (15100) को दिखाएँ।", "")],
        [("ದಿನಾಂಕಗಳು, ಗಡುವುಗಳು ಮತ್ತು ಹಾಜರಾಗಬೇಕಾದ ಸ್ಥಳಗಳನ್ನು ಹುಡುಕಿ ಬರೆದಿಡಿ.", "urgent"),
         ("ಖಚಿತವಿಲ್ಲದಿದ್ದರೆ ವಕೀಲರಿಗೆ ಅಥವಾ ಕಾನೂನು ನೆರವು ಕಚೇರಿಗೆ (15100) ತೋರಿಸಿ.", "")]),
  rights=(["Anyone eligible can approach a District Legal Services Authority for free legal advice."],
          ["पात्र व्यक्ति निःशुल्क कानूनी सलाह के लिए ज़िला विधिक सेवा प्राधिकरण जा सकता है।"],
          ["ಅರ್ಹರು ಉಚಿತ ಕಾನೂನು ಸಲಹೆಗಾಗಿ ಜಿಲ್ಲಾ ಕಾನೂನು ಸೇವಾ ಪ್ರಾಧಿಕಾರವನ್ನು ಸಂಪರ್ಕಿಸಬಹುದು."])),
}

# glossary: pattern -> (term, en, hi, kn)
GLOSS = [
 (r"cognizable|संज्ञेय|ಸಂಜ್ಞೆಯ", ("Cognizable offence", "A serious offence where the police can register an FIR and arrest without a court's warrant.", "गंभीर अपराध जिसमें पुलिस बिना अदालती वारंट के FIR दर्ज कर सकती है और गिरफ़्तार कर सकती है।", "ಗಂಭೀರ ಅಪರಾಧ; ನ್ಯಾಯಾಲಯದ ವಾರೆಂಟ್ ಇಲ್ಲದೆ ಪೊಲೀಸರು ಎಫ್‌ಐಆರ್ ದಾಖಲಿಸಿ ಬಂಧಿಸಬಹುದು.")),
 (r"non-?cognizable", ("Non-cognizable offence", "A less serious offence where the police need a Magistrate's permission to investigate or arrest.", "कम गंभीर अपराध जिसमें जाँच या गिरफ़्तारी के लिए पुलिस को मजिस्ट्रेट की अनुमति चाहिए।", "ಕಡಿಮೆ ಗಂಭೀರ ಅಪರಾಧ; ತನಿಖೆ ಅಥವಾ ಬಂಧನಕ್ಕೆ ಪೊಲೀಸರಿಗೆ ಮ್ಯಾಜಿಸ್ಟ್ರೇಟ್ ಅನುಮತಿ ಬೇಕು.")),
 (r"\bbail\b|bailable|जमानत|ज़मानत|ಜಾಮೀನು", ("Bail", "Release from custody on a promise (and often money or a surety) to appear whenever required. In a bailable offence it is your right; in a non-bailable offence the court decides.", "हिरासत से रिहाई, जिसमें ज़रूरत पर पेश होने का वादा (और अक्सर पैसा या ज़मानती) होता है। जमानती अपराध में यह आपका अधिकार है; गैर-जमानती में अदालत तय करती है।", "ಬೇಕಾದಾಗ ಹಾಜರಾಗುವ ಭರವಸೆಯ ಮೇಲೆ (ಹೆಚ್ಚಾಗಿ ಹಣ ಅಥವಾ ಜಾಮೀನುದಾರರೊಂದಿಗೆ) ಬಂಧನದಿಂದ ಬಿಡುಗಡೆ. ಜಾಮೀನೀಯ ಅಪರಾಧದಲ್ಲಿ ಇದು ಹಕ್ಕು; ಜಾಮೀನೇತರದಲ್ಲಿ ನ್ಯಾಯಾಲಯ ನಿರ್ಧರಿಸುತ್ತದೆ.")),
 (r"complainant|informant|शिकायतकर्ता|ದೂರುದಾರ", ("Complainant / informant", "The person who reported the incident to the police.", "वह व्यक्ति जिसने घटना की सूचना पुलिस को दी।", "ಘಟನೆಯನ್ನು ಪೊಲೀಸರಿಗೆ ತಿಳಿಸಿದ ವ್ಯಕ್ತಿ.")),
 (r"accused|आरोपी|ಆರೋಪಿ", ("Accused", "The person the complaint names as having done the offence. Being named does not mean guilty.", "जिस व्यक्ति पर शिकायत में अपराध करने का आरोप है। नाम होने का मतलब दोषी होना नहीं।", "ದೂರಿನಲ್ಲಿ ಅಪರಾಧ ಮಾಡಿದ್ದಾರೆ ಎಂದು ಹೆಸರಿಸಿದ ವ್ಯಕ್ತಿ. ಹೆಸರಿರುವುದು ಅಪರಾಧಿ ಎಂದಲ್ಲ.")),
 (r"investigating officer|\bI\.?O\.?\b|जाँच अधिकारी|ತನಿಖಾಧಿಕಾರಿ", ("Investigating Officer (IO)", "The police officer in charge of looking into the case. Your main point of contact.", "मामले की जाँच करने वाला पुलिस अधिकारी। आपका मुख्य संपर्क।", "ಪ್ರಕರಣದ ತನಿಖೆ ಮಾಡುವ ಪೊಲೀಸ್ ಅಧಿಕಾರಿ. ನಿಮ್ಮ ಮುಖ್ಯ ಸಂಪರ್ಕ.")),
 (r"summons|समन|ಸಮನ್ಸ್", ("Summons", "An order to appear before a court or officer on a given date.", "किसी तारीख़ को अदालत या अधिकारी के सामने पेश होने का आदेश।", "ನಿರ್ದಿಷ್ಟ ದಿನಾಂಕದಂದು ನ್ಯಾಯಾಲಯ ಅಥವಾ ಅಧಿಕಾರಿಯ ಮುಂದೆ ಹಾಜರಾಗಲು ಆದೇಶ.")),
 (r"warrant|वारंट|ವಾರೆಂಟ್", ("Warrant", "A court order allowing the police to arrest a person or search a place.", "पुलिस को किसी को गिरफ़्तार करने या जगह की तलाशी लेने की अनुमति देने वाला अदालती आदेश।", "ವ್ಯಕ್ತಿಯನ್ನು ಬಂಧಿಸಲು ಅಥವಾ ಸ್ಥಳದ ಶೋಧನೆಗೆ ಪೊಲೀಸರಿಗೆ ಅನುಮತಿ ನೀಡುವ ನ್ಯಾಯಾಲಯದ ಆದೇಶ.")),
 (r"charge[\s-]?sheet|final report|आरोप[\s-]?पत्र|ದೋಷಾರೋಪ", ("Charge sheet", "The police's final report to the court after the investigation, saying who they think committed the offence.", "जाँच के बाद अदालत को दी गई पुलिस की अंतिम रिपोर्ट, जिसमें बताया जाता है कि उनके अनुसार अपराध किसने किया।", "ತನಿಖೆಯ ನಂತರ ನ್ಯಾಯಾಲಯಕ್ಕೆ ಪೊಲೀಸರ ಅಂತಿಮ ವರದಿ; ಅಪರಾಧ ಯಾರು ಮಾಡಿದರು ಎಂದು ಅವರು ಭಾವಿಸುತ್ತಾರೆ ಎಂಬುದನ್ನು ತಿಳಿಸುತ್ತದೆ.")),
 (r"anticipatory", ("Anticipatory bail", "Asking the court for bail in advance, because you fear arrest.", "गिरफ़्तारी के डर से पहले ही अदालत से ज़मानत माँगना।", "ಬಂಧನದ ಭಯದಿಂದ ಮುಂಚಿತವಾಗಿಯೇ ನ್ಯಾಯಾಲಯದಿಂದ ಜಾಮೀನು ಕೇಳುವುದು.")),
 (r"\bu/?\s?s\b|under section|\br/?w\b|read with", ("u/s and r/w", "'u/s' means 'under section'. 'r/w' means 'read with': two sections applied together.", "'u/s' का मतलब 'धारा के अंतर्गत'। 'r/w' का मतलब 'के साथ पढ़ें': दो धाराएँ साथ लागू।", "'u/s' ಎಂದರೆ 'ಸೆಕ್ಷನ್ ಅಡಿಯಲ್ಲಿ'. 'r/w' ಎಂದರೆ 'ಜೊತೆಗೆ ಓದಿ': ಎರಡು ಸೆಕ್ಷನ್‌ಗಳು ಒಟ್ಟಿಗೆ ಅನ್ವಯ.")),
 (r"\bBNS\b|bharatiya nyaya", ("BNS / BNSS", "The new criminal laws that replaced the IPC (BNS) and the CrPC (BNSS) on 1 July 2024.", "1 जुलाई 2024 से IPC की जगह BNS और CrPC की जगह BNSS नए आपराधिक कानून हैं।", "1 ಜುಲೈ 2024ರಿಂದ IPC ಬದಲಿಗೆ BNS ಮತ್ತು CrPC ಬದಲಿಗೆ BNSS ಹೊಸ ಕ್ರಿಮಿನಲ್ ಕಾನೂನುಗಳು.")),
 (r"magistrate|मजिस्ट्रेट|ಮ್ಯಾಜಿಸ್ಟ್ರೇಟ್", ("Magistrate", "A judge of the lowest criminal courts, who handles most early steps in a case.", "सबसे निचली आपराधिक अदालतों का न्यायाधीश, जो मामले के अधिकांश शुरुआती चरण देखता है।", "ಕೆಳ ಹಂತದ ಕ್ರಿಮಿನಲ್ ನ್ಯಾಯಾಲಯದ ನ್ಯಾಯಾಧೀಶರು; ಪ್ರಕರಣದ ಆರಂಭಿಕ ಹಂತಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತಾರೆ.")),
]

DISC = ("This is a plain-language guide made by software from the text of your document. It is not legal advice and can miss details. Please check with a lawyer or legal aid (15100) before acting.",
        "यह आपके दस्तावेज़ के पाठ से सॉफ़्टवेयर द्वारा बनाई गई सरल भाषा की मार्गदर्शिका है। यह कानूनी सलाह नहीं है और कुछ बातें छूट सकती हैं। कार्रवाई से पहले वकील या विधिक सहायता (15100) से जाँच करें।",
        "ಇದು ನಿಮ್ಮ ದಾಖಲೆಯ ಪಠ್ಯದಿಂದ ಸಾಫ್ಟ್‌ವೇರ್ ರಚಿಸಿದ ಸರಳ ಭಾಷೆಯ ಮಾರ್ಗದರ್ಶಿ. ಇದು ಕಾನೂನು ಸಲಹೆಯಲ್ಲ ಮತ್ತು ವಿವರಗಳು ತಪ್ಪಬಹುದು. ಕ್ರಮ ಕೈಗೊಳ್ಳುವ ಮೊದಲು ವಕೀಲರು ಅಥವಾ ಕಾನೂನು ನೆರವು (15100) ಬಳಿ ಪರಿಶೀಲಿಸಿ.")

NOTE = {
 "nonbail": ("'Non-bailable' does not mean you will definitely stay in jail. It means bail is not an automatic right and the court decides.", "'गैर-जमानती' का मतलब यह नहीं कि आप निश्चित रूप से जेल में रहेंगे। इसका अर्थ है कि ज़मानत स्वतः अधिकार नहीं, अदालत तय करती है।", "'ಜಾಮೀನೇತರ' ಎಂದರೆ ನೀವು ಖಂಡಿತ ಜೈಲಿನಲ್ಲಿರುತ್ತೀರಿ ಎಂದಲ್ಲ. ಜಾಮೀನು ಸ್ವಯಂಚಾಲಿತ ಹಕ್ಕಲ್ಲ, ನ್ಯಾಯಾಲಯ ನಿರ್ಧರಿಸುತ್ತದೆ ಎಂದರ್ಥ."),
 "nosec": ("We could not find any section numbers in this text. If the document has them, check the scan or paste the text again.", "इस पाठ में हमें कोई धारा संख्या नहीं मिली। यदि दस्तावेज़ में हैं तो स्कैन जाँचें या पाठ फिर चिपकाएँ।", "ಈ ಪಠ್ಯದಲ್ಲಿ ಯಾವುದೇ ಸೆಕ್ಷನ್ ಸಂಖ್ಯೆ ಸಿಗಲಿಲ್ಲ. ದಾಖಲೆಯಲ್ಲಿ ಇದ್ದರೆ ಸ್ಕ್ಯಾನ್ ಪರಿಶೀಲಿಸಿ ಅಥವಾ ಪಠ್ಯವನ್ನು ಮತ್ತೆ ಅಂಟಿಸಿ."),
 "unknown": ("We do not have a plain explanation for some sections ({s}). Ask a lawyer what they mean.", "कुछ धाराओं ({s}) की सरल व्याख्या हमारे पास नहीं है। वकील से पूछें कि उनका क्या अर्थ है।", "ಕೆಲವು ಸೆಕ್ಷನ್‌ಗಳಿಗೆ ({s}) ಸರಳ ವಿವರಣೆ ನಮ್ಮ ಬಳಿ ಇಲ್ಲ. ಅವುಗಳ ಅರ್ಥವನ್ನು ವಕೀಲರನ್ನು ಕೇಳಿ."),
 "en_only": ("Some section explanations are shown in English only.", "कुछ धाराओं की व्याख्या केवल अंग्रेज़ी में है।", "ಕೆಲವು ಸೆಕ್ಷನ್ ವಿವರಣೆಗಳು ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಮಾತ್ರ ಇವೆ."),
 "old_new": ("Since 1 July 2024 the BNS replaced the IPC. An older document may show IPC numbers; we show the new BNS number alongside where we know it.", "1 जुलाई 2024 से BNS ने IPC की जगह ली है। पुराने दस्तावेज़ में IPC संख्याएँ हो सकती हैं; जहाँ पता है वहाँ हम नई BNS संख्या साथ दिखाते हैं।", "1 ಜುಲೈ 2024ರಿಂದ BNS IPC ಬದಲಿಸಿದೆ. ಹಳೆಯ ದಾಖಲೆಯಲ್ಲಿ IPC ಸಂಖ್ಯೆಗಳಿರಬಹುದು; ತಿಳಿದಿರುವಲ್ಲಿ ಹೊಸ BNS ಸಂಖ್ಯೆಯನ್ನು ಜೊತೆಗೆ ತೋರಿಸುತ್ತೇವೆ."),
}

def explain(text, lang="en", classify=None):
    lang = lang if lang in LI else "en"; i = LI[lang]
    text = (text or "").replace("\r", "")
    typ = detect_type(text); T = TYPES[typ]
    fields = extract_fields(text)
    raw = find_sections(text)
    if typ == "fir": raw = [x for x in raw if x not in (("BNSS", "173"), ("CrPC", "154"))]
    secs = [describe_section(a, n, lang) for a, n in raw][:14]
    lab = LABELS[lang]
    facts = [dict(k=lab[k], v=v) for k, v in fields.items() if k in lab and v and not (typ in ("fir",) and k in ("appear", "deadline", "court", "case", "cheque", "advocate"))]
    # summary paragraph
    bits = []
    if typ == "fir":
        who = fields.get("ps", ""); no = fields.get("fir_no", "")
        en = "This FIR" + (f" (No. {no})" if no else "") + (f" was registered at {who} police station" if who else " was registered") + (f" on {fields['rep']}" if fields.get("rep") else "") + "."
        if fields.get("occ"): en += f" The incident is said to have happened on {fields['occ']}" + (f" at {fields['place']}" if fields.get("place") else "") + "."
        if secs: en += " The police have applied " + ", ".join((s["act"] + " " + s["section"]).strip() for s in secs[:5]) + "."
        hi = "यह FIR" + (f" (संख्या {no})" if no else "") + (f" {who} थाने में" if who else "") + " दर्ज की गई" + (f" ({fields['rep']})" if fields.get("rep") else "") + "।"
        if fields.get("occ"): hi += f" घटना {fields['occ']} को" + (f" {fields['place']} में" if fields.get("place") else "") + " हुई बताई गई है।"
        if secs: hi += " पुलिस ने ये धाराएँ लगाई हैं: " + ", ".join((s["act"] + " " + s["section"]).strip() for s in secs[:5]) + "।"
        kn = "ಈ ಎಫ್‌ಐಆರ್" + (f" (ಸಂಖ್ಯೆ {no})" if no else "") + (f" {who} ಠಾಣೆಯಲ್ಲಿ" if who else "") + " ದಾಖಲಾಗಿದೆ" + (f" ({fields['rep']})" if fields.get("rep") else "") + "."
        if fields.get("occ"): kn += f" ಘಟನೆ {fields['occ']} ರಂದು" + (f" {fields['place']} ನಲ್ಲಿ" if fields.get("place") else "") + " ನಡೆದಿದೆ ಎಂದು ಹೇಳಲಾಗಿದೆ."
        if secs: kn += " ಪೊಲೀಸರು ಈ ಸೆಕ್ಷನ್‌ಗಳನ್ನು ಅನ್ವಯಿಸಿದ್ದಾರೆ: " + ", ".join((s["act"] + " " + s["section"]).strip() for s in secs[:5]) + "."
        summary = (en, hi, kn)[i]
    else:
        summary = ""
    notes = []
    if not secs and typ in ("fir", "police_notice", "other"): notes.append(NOTE["nosec"][i])
    unk = [(s["act"] + " " + s["section"]).strip() for s in secs if not s["known"]]
    if unk: notes.append(NOTE["unknown"][i].format(s=", ".join(unk[:6])))
    if any("non-bailable" in (s.get("cog", "") + " " + s.get("bail", "")).lower() for s in secs): notes.append(NOTE["nonbail"][i])
    if any(s["act"] == "IPC" for s in secs): notes.append(NOTE["old_new"][i])
    if lang != "en" and any(s["known"] and not s.get("lang_ok", True) for s in secs): notes.append(NOTE["en_only"][i])
    # glossary
    gl, seen = [], set()
    blob = text + " " + " ".join((s.get("cog", "") + " " + s.get("bail", "")) for s in secs)
    for rx, (term, en, hi, kn) in GLOSS:
        if term in seen: continue
        if re.search(rx, blob, re.I):
            seen.add(term); gl.append(dict(term=term if lang == "en" else {"hi": term, "kn": term}[lang], meaning=(en, hi, kn)[i]))
    # offence guess from narrative
    guess = None
    if classify and typ in ("fir", "other", "legal_notice") and len(text) > 60:
        m = re.search(r"(?:brief facts|details of (?:the )?(?:complaint|information|offence)|complaint|statement|narrative|contents of (?:the )?(?:complaint|information))\s*[:.\-]?\s*(.{60,1500})", text, re.I | re.S)
        narr = m.group(1) if m else text[:1200]
        try: guess = classify(narr, lang)
        except Exception: guess = None
    return dict(type=typ, type_label=T["label"][i], headline=T["head"][i], summary=summary, facts=facts, sections=secs,
                means=T["means"][i], todo=[dict(t=a, u=b) for a, b in T["todo"][i]], rights=T["rights"][i], notes=notes,
                glossary=gl, guess=guess, disclaimer=DISC[i], chars=len(text))
