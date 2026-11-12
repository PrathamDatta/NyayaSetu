"""Legal knowledge base: offences -> BNS/IPC mapping, plain-language notes, question sets.

Section numbers follow the Bharatiya Nyaya Sanhita, 2023 (in force 1 Jul 2024) with the old IPC
equivalent alongside. This is a student-project mapping, NOT legal advice - verify before relying on it.
(en, hi, kn) tuples are used wherever text is shown in the UI language.
"""

# doc: fir = cognizable offence -> complaint for FIR | ncr = non-cognizable -> complaint for NC report
#      lost = lost-property report | missing = missing-person complaint | none = not a police/FIR matter
OFFENCES = {
"theft": dict(
  name=("Theft", "चोरी", "ಕಳ್ಳತನ"),
  sum=("Someone dishonestly took your movable property without your consent, without using force or threats.",
       "किसी ने बिना आपकी सहमति के, बिना बल या धमकी के, आपकी चल संपत्ति बेईमानी से ले ली।",
       "ಬಲ ಅಥವಾ ಬೆದರಿಕೆ ಇಲ್ಲದೆ, ನಿಮ್ಮ ಒಪ್ಪಿಗೆ ಇಲ್ಲದೆ ಯಾರೋ ನಿಮ್ಮ ಚರ ಆಸ್ತಿಯನ್ನು ಅಪ್ರಾಮಾಣಿಕವಾಗಿ ತೆಗೆದುಕೊಂಡರು."),
  bns="303(2)", ipc="379", other="", cog="Cognizable, non-bailable", pun="Up to 3 years, or fine, or both",
  doc="fir",
  confuse="People say 'robbery' or 'snatching'. If no force/threat was used and nobody grabbed it from you, it is theft. "
          "If it was a lost item (nobody took it), it is a lost-property report, not theft.",
  tip="Block your SIM/cards immediately and note the phone IMEI. Tell the bus/metro staff if it happened there.",
  qs=["s_items", "s_total", "s_lastseen", "s_transport", "s_cctv", "s_ids"]),

"vehicle_theft": dict(
  name=("Vehicle theft", "वाहन चोरी", "ವಾಹನ ಕಳ್ಳತನ"),
  sum=("Your vehicle was taken away without your permission.",
       "आपका वाहन आपकी अनुमति के बिना ले जाया गया।",
       "ನಿಮ್ಮ ಅನುಮತಿಯಿಲ್ಲದೆ ನಿಮ್ಮ ವಾಹನವನ್ನು ತೆಗೆದುಕೊಂಡು ಹೋಗಲಾಗಿದೆ."),
  bns="303(2)", ipc="379", other="", cog="Cognizable, non-bailable", pun="Up to 3 years, or fine, or both",
  doc="fir",
  confuse="A vehicle taken by force or threat from you is robbery/snatching; one taken from a parking spot is theft.",
  tip="Keep your RC copy, insurance and key details handy; the insurer will need the FIR copy. Check if an e-FIR/online option is available for vehicle theft on the Karnataka State Police site.",
  qs=["s_vehicle", "s_total", "s_lastseen", "s_cctv", "s_ids", "s_evidence"]),

"burglary": dict(
  name=("House-breaking / burglary", "सेंधमारी / घर में चोरी", "ಮನೆಗಳ್ಳತನ"),
  sum=("Someone broke into a house or shop and committed theft there.",
       "किसी ने घर या दुकान में घुसकर चोरी की।",
       "ಯಾರೋ ಮನೆ ಅಥವಾ ಅಂಗಡಿಗೆ ನುಗ್ಗಿ ಕಳ್ಳತನ ಮಾಡಿದರು."),
  bns="331 (house-breaking), 305(a) (theft in a dwelling)", ipc="453-458, 380", other="",
  cog="Cognizable, non-bailable", pun="Up to 2-10 years depending on the section (more if done at night)",
  doc="fir",
  confuse="'Robbery' means force/threat against a person. Entering and stealing while nobody confronts you is burglary / theft in a dwelling.",
  tip="Do not touch the broken lock, doors or cupboards; the police may take fingerprints.",
  qs=["s_entry", "s_items", "s_total", "s_lastseen", "s_cctv", "s_ids"]),

"snatching": dict(
  name=("Snatching", "झपटमारी", "ಕಿತ್ತುಕೊಳ್ಳುವಿಕೆ (ಸ್ನ್ಯಾಚಿಂಗ್)"),
  sum=("Something was suddenly grabbed from your hand or body and the person ran or rode away.",
       "आपके हाथ या शरीर से कोई चीज़ अचानक छीनी गई और व्यक्ति भाग गया।",
       "ನಿಮ್ಮ ಕೈ ಅಥವಾ ದೇಹದಿಂದ ಏನನ್ನೋ ಥಟ್ಟನೆ ಕಿತ್ತುಕೊಂಡು ವ್ಯಕ್ತಿ ಓಡಿಹೋದ."),
  bns="304", ipc="(new offence; earlier treated as theft/robbery)", other="", cog="Cognizable, non-bailable",
  pun="Up to 3 years and fine", doc="fir",
  confuse="Snatching is a separate offence in the BNS. It becomes 'robbery' if you were hurt or threatened with hurt.",
  tip="Note the direction and vehicle number if you saw it; nearby shops often have CCTV.",
  qs=["s_items", "s_total", "s_escape", "s_count", "s_weapon", "s_cctv", "s_injury"]),

"robbery": dict(
  name=("Robbery", "डकैती-जैसी लूट (रॉबरी)", "ದರೋಡೆ"),
  sum=("Property was taken from you using force, or by putting you in fear of hurt or death.",
       "बल प्रयोग या चोट/मौत के डर से आपसे संपत्ति ली गई।",
       "ಬಲ ಪ್ರಯೋಗ ಅಥವಾ ಹಾನಿ/ಸಾವಿನ ಭಯ ಹುಟ್ಟಿಸಿ ನಿಮ್ಮಿಂದ ಆಸ್ತಿ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ."),
  bns="309 (robbery; punishment 309(4))", ipc="390-392", other="", cog="Cognizable, non-bailable",
  pun="Rigorous imprisonment up to 10 years and fine (up to 14 years on a highway at night); more if hurt is caused",
  doc="fir",
  confuse="Many people say 'theft' for everything. Force or threat while taking = robbery; secret taking = theft; sudden grab = snatching.",
  tip="Get medical attention first if hurt - the medical report becomes evidence. Call 112 if the people are still nearby.",
  qs=["s_items", "s_total", "s_weapon", "s_count", "s_injury", "s_escape", "s_cctv"]),

"dacoity": dict(
  name=("Dacoity (gang robbery)", "डकैती", "ಡಕಾಯಿತಿ"),
  sum=("Five or more people together committed or attempted a robbery.",
       "पाँच या अधिक लोगों ने मिलकर लूट की या करने की कोशिश की।",
       "ಐದು ಅಥವಾ ಹೆಚ್ಚು ಜನರು ಸೇರಿ ದರೋಡೆ ಮಾಡಿದರು ಅಥವಾ ಮಾಡಲು ಪ್ರಯತ್ನಿಸಿದರು."),
  bns="310(2)", ipc="391, 395", other="", cog="Cognizable, non-bailable",
  pun="Imprisonment for life, or rigorous imprisonment up to 10 years, and fine", doc="fir",
  confuse="Dacoity is robbery by 5 or more persons. Fewer than five = robbery.",
  tip="Call 112 right away. Write down everything you remember about the group while it is fresh.",
  qs=["s_count", "s_weapon", "s_items", "s_total", "s_injury", "s_escape"]),

"extortion": dict(
  name=("Extortion", "जबरन वसूली", "ಸುಲಿಗೆ"),
  sum=("Someone is threatening you to hand over money or something valuable.",
       "कोई धमकी देकर आपसे पैसे या कीमती चीज़ मांग रहा है।",
       "ಯಾರೋ ಬೆದರಿಸಿ ನಿಮ್ಮಿಂದ ಹಣ ಅಥವಾ ಬೆಲೆಬಾಳುವ ವಸ್ತು ಕೇಳುತ್ತಿದ್ದಾರೆ."),
  bns="308", ipc="383-384", other="(IT Act s.66E / 67 if intimate images are used)", cog="Cognizable, non-bailable",
  pun="Up to 7 years, or fine, or both (more if the threat is of death or grievous hurt)", doc="fir",
  confuse="It is not 'robbery' unless the money is taken on the spot by immediate force. Threat of future harm to get money = extortion.",
  tip="Save every message, call log and bank transfer proof. Do not pay more.",
  qs=["s_demand", "s_threat", "s_txn", "s_relation", "s_evidence", "s_platform"]),

"cheating": dict(
  name=("Cheating", "धोखाधड़ी", "ವಂಚನೆ"),
  sum=("Someone deceived you with a lie or false promise and got money or property from you.",
       "किसी ने झूठ या झूठे वादे से आपसे पैसे या संपत्ति ली।",
       "ಯಾರೋ ಸುಳ್ಳು ಅಥವಾ ಸುಳ್ಳು ಭರವಸೆಯಿಂದ ನಿಮ್ಮಿಂದ ಹಣ ಅಥವಾ ಆಸ್ತಿ ಪಡೆದರು."),
  bns="318(4) (cheating and delivery of property)", ipc="415-420", other="", cog="Cognizable, non-bailable (for inducing delivery of property)",
  pun="Up to 7 years and fine", doc="fir",
  confuse="A plain broken promise or unpaid loan is a civil matter. It is cheating only if the person lied or intended to deceive from the very start.",
  tip="Collect receipts, chats, bank statements, and the person's phone number / account details.",
  qs=["s_txn", "s_agreement", "s_relation", "s_evidence", "s_total", "s_previous"]),

"cyber_fraud": dict(
  name=("Online / cyber fraud", "ऑनलाइन / साइबर धोखाधड़ी", "ಆನ್‌ಲೈನ್ / ಸೈಬರ್ ವಂಚನೆ"),
  sum=("You were cheated through a phone call, link, app, website or social media.",
       "आपको फोन, लिंक, ऐप, वेबसाइट या सोशल मीडिया से ठगा गया।",
       "ಫೋನ್ ಕರೆ, ಲಿಂಕ್, ಆ್ಯಪ್, ವೆಬ್‌ಸೈಟ್ ಅಥವಾ ಸಾಮಾಜಿಕ ಜಾಲತಾಣದ ಮೂಲಕ ನಿಮಗೆ ಮೋಸ ಮಾಡಲಾಗಿದೆ."),
  bns="318(4)", ipc="420", other="IT Act 2000 s.66C (identity theft), s.66D (cheating by impersonation using a computer)",
  cog="Cognizable (IT Act s.66D: cognizable, bailable)", pun="Up to 7 years (BNS) / up to 3 years + fine up to Rs 1 lakh (IT Act 66D)", doc="fir",
  confuse="It is not 'hacking' if you shared the OTP / clicked the link yourself - it is still cheating, and still reportable.",
  tip="URGENT: call 1930 (National Cyber Crime helpline) and report on cybercrime.gov.in within hours; early reports let the bank freeze the money.",
  qs=["s_txn", "s_platform", "s_total", "s_evidence", "s_police_called", "s_ids"]),

"breach_of_trust": dict(
  name=("Criminal breach of trust", "आपराधिक न्यास भंग", "ನಂಬಿಕೆ ದ್ರೋಹ"),
  sum=("You trusted someone with money or property and they dishonestly misused or kept it.",
       "आपने किसी पर भरोसा करके पैसे या संपत्ति सौंपी और उसने बेईमानी से उसका दुरुपयोग किया।",
       "ನೀವು ನಂಬಿ ಹಣ ಅಥವಾ ಆಸ್ತಿ ಒಪ್ಪಿಸಿದ್ದೀರಿ, ಅವರು ಅಪ್ರಾಮಾಣಿಕವಾಗಿ ದುರುಪಯೋಗ ಮಾಡಿದರು."),
  bns="316(2)", ipc="405-406", other="", cog="Cognizable, non-bailable", pun="Up to 5 years, or fine, or both (more for clerks/servants and agents)",
  doc="fir",
  confuse="Different from theft: here the property was handed to the person willingly, and they betrayed that trust.",
  tip="Gather proof of handing over (messages, receipts, witnesses) and of the demand to return it.",
  qs=["s_items", "s_total", "s_relation", "s_agreement", "s_evidence", "s_previous"]),

"forgery": dict(
  name=("Forgery", "जालसाज़ी", "ನಕಲಿ ದಾಖಲೆ (ಫೋರ್ಜರಿ)"),
  sum=("Someone made a false document, signature or seal to cheat or harm you.",
       "किसी ने आपको धोखा देने या नुकसान पहुँचाने के लिए जाली दस्तावेज़, हस्ताक्षर या मुहर बनाई।",
       "ನಿಮಗೆ ಮೋಸ ಅಥವಾ ಹಾನಿ ಮಾಡಲು ಯಾರೋ ನಕಲಿ ದಾಖಲೆ, ಸಹಿ ಅಥವಾ ಮುದ್ರೆ ಮಾಡಿದರು."),
  bns="336, 338, 340", ipc="463-471", other="", cog="Varies: simple forgery is non-cognizable; forging valuable security / will / for cheating is cognizable",
  pun="Up to 2 years for simple forgery; up to life for forging valuable security or a will", doc="fir",
  confuse="'Fraud' and 'forgery' are different: forgery is specifically about fake documents / signatures.",
  tip="Get certified copies of the original and the forged document (e.g. from the Sub-Registrar) before filing.",
  qs=["s_docs", "s_property", "s_relation", "s_evidence", "s_previous", "s_total"]),

"mischief": dict(
  name=("Mischief (damage to property)", "संपत्ति को नुकसान (शरारत)", "ಆಸ್ತಿ ಹಾನಿ"),
  sum=("Someone deliberately damaged or destroyed your property.",
       "किसी ने जानबूझकर आपकी संपत्ति को नुकसान पहुँचाया या नष्ट किया।",
       "ಯಾರೋ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ನಿಮ್ಮ ಆಸ್ತಿಗೆ ಹಾನಿ ಮಾಡಿದರು."),
  bns="324", ipc="425-440", other="", cog="Usually non-cognizable for minor damage; cognizable if serious (fire, large loss)",
  pun="Ranges from up to 3 months to up to 5 years depending on the amount of damage", doc="fir",
  confuse="'Vandalism' is not a legal term in India; the offence is called mischief.",
  tip="Photograph the damage with date and take a repair estimate - it supports the value of loss.",
  qs=["s_items", "s_total", "s_count", "s_relation", "s_cctv", "s_evidence"]),

"criminal_trespass": dict(
  name=("Criminal / house trespass", "आपराधिक अतिचार", "ಅಪರಾಧಿಕ ಅತಿಕ್ರಮ ಪ್ರವೇಶ"),
  sum=("Someone entered or stayed on your property without permission to commit an offence or to annoy or intimidate you.",
       "किसी ने बिना अनुमति आपकी संपत्ति में प्रवेश किया या रुका, अपराध या डराने के इरादे से।",
       "ಯಾರೋ ಅಪರಾಧ ಅಥವಾ ಬೆದರಿಕೆಯ ಉದ್ದೇಶದಿಂದ ಅನುಮತಿಯಿಲ್ಲದೆ ನಿಮ್ಮ ಆಸ್ತಿಯೊಳಗೆ ಪ್ರವೇಶಿಸಿದರು ಅಥವಾ ಉಳಿದರು."),
  bns="329", ipc="441-448", other="", cog="Generally non-cognizable (house-trespass with preparation to hurt is cognizable)",
  pun="Up to 3 months (criminal trespass) / up to 1 year (house trespass), or fine, or both", doc="ncr",
  confuse="Disputes about who owns the land are civil; the police act only on the unlawful entry / threat.",
  tip="If it is a land ownership dispute, also consult a lawyer for civil remedies.",
  qs=["s_property", "s_relation", "s_count", "s_threat", "s_evidence", "s_previous"]),

"lost_property": dict(
  name=("Lost property (not a crime)", "खोया हुआ सामान (अपराध नहीं)", "ಕಳೆದುಹೋದ ವಸ್ತು (ಅಪರಾಧವಲ್ಲ)"),
  sum=("Nobody stole it - you lost or misplaced it. You need a lost-property report, not an FIR.",
       "किसी ने चुराया नहीं - आपसे खो गया। आपको FIR नहीं, खोया-सामान रिपोर्ट चाहिए।",
       "ಯಾರೂ ಕದ್ದಿಲ್ಲ - ನೀವು ಕಳೆದುಕೊಂಡಿದ್ದೀರಿ. ನಿಮಗೆ ಎಫ್‌ಐಆರ್ ಅಲ್ಲ, ಕಳೆದುಹೋದ ವಸ್ತುವಿನ ವರದಿ ಬೇಕು."),
  bns="-", ipc="-", other="Not an offence", cog="Not applicable", pun="Not applicable", doc="lost",
  confuse="Saying 'stolen' when it was only lost can create trouble later. If you believe someone took it, say so - then it is theft.",
  tip="Karnataka Police have an online lost-report facility for documents/articles (check the current KSP website). Use the report for duplicate documents, SIM and insurance.",
  qs=["s_items", "s_lastseen", "s_ids", "s_transport", "s_total"]),

"missing_person": dict(
  name=("Missing person", "लापता व्यक्ति", "ಕಾಣೆಯಾದ ವ್ಯಕ್ತಿ"),
  sum=("A person is missing. Report it immediately - there is no waiting period.",
       "कोई व्यक्ति लापता है। तुरंत रिपोर्ट करें - इंतज़ार की कोई अवधि नहीं है।",
       "ವ್ಯಕ್ತಿ ಕಾಣೆಯಾಗಿದ್ದಾರೆ. ತಕ್ಷಣ ವರದಿ ಮಾಡಿ - ಕಾಯುವ ಅಗತ್ಯವಿಲ್ಲ."),
  bns="137 (if kidnapping is suspected)", ipc="363", other="Missing-person complaint (a case may be registered, esp. for minors)",
  cog="Cognizable if a minor / kidnapping is suspected", pun="Not applicable for a plain missing report", doc="missing",
  confuse="There is no '24-hour rule'. Police must register a missing complaint immediately, and a missing child is treated seriously.",
  tip="Carry a recent photo. Call 112 / 1098 (Childline) if the missing person is a child.",
  qs=["s_age", "s_missing_desc", "s_lastseen", "s_relation", "s_police_called", "s_evidence"]),

"cheque_bounce": dict(
  name=("Cheque dishonour (bounced cheque)", "चेक बाउंस", "ಚೆಕ್ ಬೌನ್ಸ್"),
  sum=("A cheque given to you was returned unpaid. This is handled through a court complaint, not an FIR.",
       "आपको दिया गया चेक अनादरित हो गया। इसमें FIR नहीं, अदालत में शिकायत होती है।",
       "ನಿಮಗೆ ನೀಡಿದ ಚೆಕ್ ಹಣ ಸಂದಾಯವಾಗದೆ ಹಿಂದಿರುಗಿದೆ. ಇದಕ್ಕೆ ಎಫ್‌ಐಆರ್ ಅಲ್ಲ, ನ್ಯಾಯಾಲಯದಲ್ಲಿ ದೂರು ನೀಡಬೇಕು."),
  bns="-", ipc="-", other="Negotiable Instruments Act, 1881 s.138", cog="Not an FIR matter (complaint to Magistrate)",
  pun="Up to 2 years or fine up to twice the cheque amount, or both", doc="none",
  confuse="A bounced cheque is not 'cheating' by default. Strict time limits apply: send a legal notice within 30 days of the bank memo, then file within 1 month after the 15-day payment period ends.",
  tip="Keep the original cheque, bank return memo and the legal notice with postal proof. Consult an advocate soon - deadlines are strict.",
  qs=[]),

"hurt": dict(
  name=("Voluntarily causing hurt", "जानबूझकर चोट पहुँचाना", "ಉದ್ದೇಶಪೂರ್ವಕ ಗಾಯ"),
  sum=("Someone physically hurt you - pain, bruises or minor injury - on purpose.",
       "किसी ने जानबूझकर आपको शारीरिक चोट पहुँचाई - दर्द, चोट के निशान या मामूली घाव।",
       "ಯಾರೋ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ನಿಮಗೆ ದೈಹಿಕ ಗಾಯ ಮಾಡಿದರು - ನೋವು, ಬಾಸು ಅಥವಾ ಸಣ್ಣ ಗಾಯ."),
  bns="115(2) (with weapon: 118(1))", ipc="319, 321, 323 (324 with weapon)", other="", cog="Non-cognizable, bailable (with a weapon: cognizable)",
  pun="Up to 1 year, or fine up to Rs 10,000, or both", doc="ncr",
  confuse="India has no offence named 'battery'. A slap/punch that causes pain or injury is 'hurt'; touching/pushing without injury is 'criminal force'; only threatening to hit is 'assault'.",
  tip="Get a medical examination (MLC) at a government hospital - it is the main proof of injury.",
  qs=["s_injury", "s_weapon", "s_relation", "s_medical", "s_count", "s_threat"]),

"grievous_hurt": dict(
  name=("Grievous hurt", "गंभीर चोट", "ಗಂಭೀರ ಗಾಯ"),
  sum=("Someone caused you a serious injury - fracture, loss of sight or hearing, disfigurement, or danger to life.",
       "किसी ने आपको गंभीर चोट पहुँचाई - हड्डी टूटना, आँख/कान की क्षति, विकृति या जान का खतरा।",
       "ಯಾರೋ ನಿಮಗೆ ಗಂಭೀರ ಗಾಯ ಮಾಡಿದರು - ಮೂಳೆ ಮುರಿತ, ದೃಷ್ಟಿ/ಶ್ರವಣ ನಷ್ಟ, ಅಂಗವಿಕಲತೆ ಅಥವಾ ಜೀವಕ್ಕೆ ಅಪಾಯ."),
  bns="117(2) (dangerous weapons: 118(2); acid: 124)", ipc="320, 325, 326, 326A", other="", cog="Cognizable, non-bailable",
  pun="Up to 7 years and fine (up to life for acid attack)", doc="fir",
  confuse="'Hurt' vs 'grievous hurt' depends on how serious the injury is, as certified by a doctor, not on how angry the attacker was.",
  tip="Treatment first. Ask the hospital for the MLC / wound certificate and keep all bills.",
  qs=["s_injury", "s_weapon", "s_medical", "s_relation", "s_count", "s_police_called"]),

"assault": dict(
  name=("Assault / criminal force", "हमले की धमकी / आपराधिक बल", "ಹಲ್ಲೆಯ ಬೆದರಿಕೆ / ಅಪರಾಧಿಕ ಬಲ"),
  sum=("Someone threatened to hit you with a gesture or tried to, or used force on you (push, grab) without causing real injury.",
       "किसी ने इशारे से मारने की धमकी दी या कोशिश की, या बिना वास्तविक चोट के बल का प्रयोग किया (धक्का, पकड़ना)।",
       "ಯಾರೋ ಸನ್ನೆಯಿಂದ ಹೊಡೆಯುವ ಬೆದರಿಕೆ ಹಾಕಿದರು ಅಥವಾ ನಿಜವಾದ ಗಾಯವಿಲ್ಲದೆ ಬಲ ಪ್ರಯೋಗಿಸಿದರು (ತಳ್ಳುವುದು, ಹಿಡಿಯುವುದು)."),
  bns="130 (assault), 129 (criminal force), 131 (punishment)", ipc="350, 351, 352", other="", cog="Non-cognizable, bailable",
  pun="Up to 3 months, or fine up to Rs 1,000, or both", doc="ncr",
  confuse="In everyday speech 'assault' means any beating. Legally, assault is only the threat/attempt (no contact needed); actual physical injury is 'hurt'. 'Battery' is not an Indian-law term.",
  tip="Even if no injury, note witnesses and CCTV. If injury appears later, the complaint can be upgraded to hurt.",
  qs=["s_threat", "s_weapon", "s_relation", "s_count", "s_evidence", "s_previous"]),

"attempt_murder": dict(
  name=("Attempt to murder", "हत्या का प्रयास", "ಕೊಲೆ ಯತ್ನ"),
  sum=("Someone tried to kill you, whether or not you were injured.",
       "किसी ने आपकी हत्या की कोशिश की, चाहे चोट लगी हो या नहीं।",
       "ಯಾರೋ ನಿಮ್ಮನ್ನು ಕೊಲ್ಲಲು ಪ್ರಯತ್ನಿಸಿದರು, ಗಾಯವಾಗಿರಲಿ ಇಲ್ಲದಿರಲಿ."),
  bns="109(1)", ipc="307", other="", cog="Cognizable, non-bailable", pun="Up to 10 years and fine; life imprisonment if hurt is caused",
  doc="fir",
  confuse="The intent to kill matters. A fight that ended in injury without such intent is 'hurt' / 'grievous hurt'.",
  tip="Call 112 and get urgent medical care. Do not wash away evidence (blood-stained clothes etc.).",
  qs=["s_weapon", "s_injury", "s_count", "s_relation", "s_medical", "s_police_called", "s_escape"]),

"murder": dict(
  name=("Murder / culpable homicide", "हत्या", "ಕೊಲೆ"),
  sum=("A person was killed. Police must be informed immediately; the information can be given by a relative or witness.",
       "किसी व्यक्ति की हत्या हुई है। तुरंत पुलिस को सूचना दें; रिश्तेदार या गवाह सूचना दे सकता है।",
       "ಒಬ್ಬ ವ್ಯಕ್ತಿಯ ಕೊಲೆಯಾಗಿದೆ. ತಕ್ಷಣ ಪೊಲೀಸರಿಗೆ ತಿಳಿಸಿ; ಸಂಬಂಧಿ ಅಥವಾ ಸಾಕ್ಷಿ ಮಾಹಿತಿ ನೀಡಬಹುದು."),
  bns="103(1) (murder), 105 (culpable homicide not amounting to murder)", ipc="299-302", other="", cog="Cognizable, non-bailable",
  pun="Death or life imprisonment, and fine (murder)", doc="fir",
  confuse="Whether it is 'murder' or 'culpable homicide' depends on intention and circumstances, which the police and court decide.",
  tip="Call 112 immediately. Do not move the body or disturb the scene.",
  qs=["s_age", "s_relation", "s_weapon", "s_police_called", "s_lastseen", "s_evidence"]),

"intimidation": dict(
  name=("Criminal intimidation (threats)", "आपराधिक धमकी", "ಅಪರಾಧಿಕ ಬೆದರಿಕೆ"),
  sum=("Someone threatened to harm you, your family, your property or your reputation to scare you.",
       "किसी ने आपको डराने के लिए आपको, परिवार, संपत्ति या प्रतिष्ठा को नुकसान पहुँचाने की धमकी दी।",
       "ಯಾರೋ ನಿಮ್ಮನ್ನು ಅಥವಾ ಕುಟುಂಬ, ಆಸ್ತಿ ಅಥವಾ ಹೆಸರನ್ನು ಹಾನಿ ಮಾಡುವುದಾಗಿ ಬೆದರಿಸಿದರು."),
  bns="351(2), 351(3) (threat of death/grievous hurt)", ipc="503, 506", other="", cog="Non-cognizable, bailable (death/grievous hurt threat: cognizable)",
  pun="Up to 2 years; up to 7 years if threatening death or grievous hurt", doc="ncr",
  confuse="It is 'extortion' only if the threat was used to get money/property; 'assault' only if there is a gesture of force.",
  tip="Screenshot messages and record call logs. Do not delete the chats.",
  qs=["s_threat", "s_relation", "s_platform", "s_evidence", "s_previous", "s_count"]),

"wrongful_restraint": dict(
  name=("Wrongful restraint / confinement", "गलत तरीके से रोकना / बंधक बनाना", "ಅಕ್ರಮ ತಡೆ / ಬಂಧನ"),
  sum=("Someone stopped you from going where you have a right to go, or locked you up.",
       "किसी ने आपको जाने से रोका जहाँ जाने का आपको हक़ है, या बंद कर दिया।",
       "ನೀವು ಹೋಗುವ ಹಕ್ಕಿರುವ ಕಡೆ ಹೋಗದಂತೆ ಯಾರೋ ತಡೆದರು ಅಥವಾ ಕೂಡಿಹಾಕಿದರು."),
  bns="126(2) (restraint), 127(2) (confinement)", ipc="339-342", other="", cog="Cognizable (confinement) / Non-cognizable (simple restraint)",
  pun="Restraint: up to 1 month; confinement: up to 1 year, or fine, or both", doc="fir",
  confuse="Blocking one direction is 'restraint'; being completely shut in is 'confinement'; if taken away by force it may be kidnapping.",
  tip="If in danger now, call 112. Note the exact duration and place you were held.",
  qs=["s_duration", "s_relation", "s_count", "s_threat", "s_evidence", "s_police_called"]),

"kidnapping": dict(
  name=("Kidnapping / abduction", "अपहरण", "ಅಪಹರಣ"),
  sum=("A person (especially a child) was taken away by force, deceit or from lawful guardianship.",
       "किसी व्यक्ति (खासकर बच्चे) को बल, छल या वैध अभिभावक से दूर ले जाया गया।",
       "ಒಬ್ಬ ವ್ಯಕ್ತಿಯನ್ನು (ವಿಶೇಷವಾಗಿ ಮಗುವನ್ನು) ಬಲ, ಮೋಸ ಅಥವಾ ಕಾನೂನುಬದ್ಧ ರಕ್ಷಕರಿಂದ ಕರೆದೊಯ್ಯಲಾಗಿದೆ."),
  bns="137 (kidnapping), 138 (abduction)", ipc="359-363, 366", other="", cog="Cognizable, non-bailable",
  pun="Up to 7 years and fine (more for ransom or a child)", doc="fir",
  confuse="Kidnapping = taking a minor/unsound person from guardianship. Abduction = forcing/deceiving anyone to move. A missing-person report is different from kidnapping.",
  tip="Call 112 immediately - speed matters. Share a recent photo and vehicle details.",
  qs=["s_age", "s_missing_desc", "s_vehicle2", "s_lastseen", "s_demand", "s_police_called", "s_count"]),

"outraging_modesty": dict(
  name=("Sexual harassment / outraging modesty of a woman", "यौन उत्पीड़न / महिला की मर्यादा भंग", "ಲೈಂಗಿಕ ಕಿರುಕುಳ / ಮಹಿಳೆಯ ಗೌರವಕ್ಕೆ ಧಕ್ಕೆ"),
  sum=("Unwanted touching, sexual remarks, gestures or demands directed at a woman.",
       "महिला के प्रति अवांछित स्पर्श, यौन टिप्पणियाँ, इशारे या माँगें।",
       "ಮಹಿಳೆಯ ಮೇಲೆ ಅನಪೇಕ್ಷಿತ ಸ್ಪರ್ಶ, ಲೈಂಗಿಕ ಮಾತು, ಸನ್ನೆ ಅಥವಾ ಬೇಡಿಕೆ."),
  bns="74 (assault/force to outrage modesty), 75 (sexual harassment), 79 (word/gesture)", ipc="354, 354A, 509",
  other="POSH Act 2013 for workplaces (Internal Committee)", cog="Cognizable (s.74, 75: non-bailable for s.74)",
  pun="s.74: 1-5 years and fine; s.75: up to 3 years; s.79: up to 3 years and fine", doc="fir",
  confuse="'Eve-teasing' is not a legal term; the law names it by what happened - touching, remarks, gestures or demands.",
  tip="You can ask for your statement to be recorded by a woman officer. At workplaces you may also approach the Internal Committee.",
  qs=["s_threat", "s_relation", "s_age", "s_evidence", "s_medical", "s_previous"]),

"stalking": dict(
  name=("Stalking", "पीछा करना (स्टॉकिंग)", "ಹಿಂಬಾಲಿಸುವಿಕೆ (ಸ್ಟಾಕಿಂಗ್)"),
  sum=("Someone repeatedly follows, contacts or watches you despite your clear disinterest.",
       "आपकी अरुचि के बावजूद कोई बार-बार आपका पीछा करता, संपर्क करता या निगरानी करता है।",
       "ನಿಮ್ಮ ಅನಾಸಕ್ತಿಯ ನಡುವೆಯೂ ಯಾರೋ ಪದೇ ಪದೇ ಹಿಂಬಾಲಿಸುತ್ತಾರೆ, ಸಂಪರ್ಕಿಸುತ್ತಾರೆ ಅಥವಾ ಗಮನಿಸುತ್ತಾರೆ."),
  bns="78", ipc="354D", other="IT Act s.66E (privacy), if photos are taken", cog="Cognizable; bailable on first conviction",
  pun="Up to 3 years and fine (first offence); up to 5 years (repeat)", doc="fir",
  confuse="Persistent contact after refusal, or monitoring online, is stalking - even if the person never touched you.",
  tip="Keep a dated log of each incident with screenshots, call logs and locations.",
  qs=["s_platform", "s_relation", "s_evidence", "s_previous", "s_police_called", "s_threat"]),

"rape": dict(
  name=("Rape / sexual assault", "बलात्कार / यौन हमला", "ಅತ್ಯಾಚಾರ / ಲೈಂಗಿಕ ದೌರ್ಜನ್ಯ"),
  sum=("Sexual intercourse or sexual acts without consent, or with a minor. You are not at fault; you can report at any police station (Zero FIR).",
       "सहमति के बिना (या नाबालिग के साथ) यौन संबंध/कृत्य। आपकी कोई गलती नहीं; आप किसी भी थाने में रिपोर्ट कर सकती/सकते हैं (ज़ीरो FIR)।",
       "ಒಪ್ಪಿಗೆ ಇಲ್ಲದೆ (ಅಥವಾ ಅಪ್ರಾಪ್ತರೊಂದಿಗೆ) ಲೈಂಗಿಕ ಕ್ರಿಯೆ. ನಿಮ್ಮ ತಪ್ಪಲ್ಲ; ಯಾವುದೇ ಠಾಣೆಯಲ್ಲಿ ದೂರು ನೀಡಬಹುದು (ಜೀರೋ ಎಫ್‌ಐಆರ್)."),
  bns="63 (definition), 64 (punishment), 65, 70 (gang rape)", ipc="375, 376", other="POCSO Act 2012 if the victim is under 18",
  cog="Cognizable, non-bailable", pun="Rigorous imprisonment of 10 years to life, and fine (more severe in aggravated cases)", doc="fir",
  confuse="Consent obtained by a false promise of marriage, fear or intoxication is not valid consent.",
  tip="Call 112 or women's helpline 1091 / 181. If recent, avoid washing or changing clothes before the medical exam. Statement is recorded by a woman officer; your identity is protected by law. This tool only prepares a draft - please seek support from a trusted person.",
  qs=["s_age", "s_relation", "s_medical", "s_police_called", "s_previous"]),

"cruelty_domestic": dict(
  name=("Cruelty by husband / in-laws (domestic violence, dowry)", "पति/ससुराल द्वारा क्रूरता (घरेलू हिंसा, दहेज)", "ಗಂಡ/ಅತ್ತೆಮನೆಯವರಿಂದ ಕ್ರೌರ್ಯ (ಕೌಟುಂಬಿಕ ಹಿಂಸೆ, ವರದಕ್ಷಿಣೆ)"),
  sum=("A married woman is being harassed or beaten by her husband or his relatives, including for dowry.",
       "विवाहित महिला को पति या उसके रिश्तेदारों द्वारा, दहेज सहित, परेशान या प्रताड़ित किया जा रहा है।",
       "ವಿವಾಹಿತ ಮಹಿಳೆಗೆ ಗಂಡ ಅಥವಾ ಅವರ ಸಂಬಂಧಿಕರು ವರದಕ್ಷಿಣೆ ಸೇರಿದಂತೆ ಕಿರುಕುಳ ಅಥವಾ ಹಲ್ಲೆ ಮಾಡುತ್ತಿದ್ದಾರೆ."),
  bns="85, 86 (cruelty), 80 (dowry death)", ipc="498A, 304B", other="Protection of Women from Domestic Violence Act 2005; Dowry Prohibition Act 1961",
  cog="Cognizable, non-bailable", pun="Up to 3 years and fine", doc="fir",
  confuse="Domestic violence can be pursued both criminally (FIR) and through a civil protection order under the DV Act.",
  tip="Helplines: 181 (women), 112. A Protection Officer / One-Stop Centre can also help with shelter and orders.",
  qs=["s_marriage", "s_children", "s_threat", "s_injury", "s_demand", "s_previous"]),

"defamation": dict(
  name=("Defamation", "मानहानि", "ಮಾನಹಾನಿ"),
  sum=("Someone made or published a false statement that damages your reputation.",
       "किसी ने आपकी प्रतिष्ठा को नुकसान पहुँचाने वाला झूठा बयान दिया या प्रकाशित किया।",
       "ಯಾರೋ ನಿಮ್ಮ ಹೆಸರಿಗೆ ಹಾನಿ ಮಾಡುವ ಸುಳ್ಳು ಹೇಳಿಕೆ ನೀಡಿದರು ಅಥವಾ ಪ್ರಕಟಿಸಿದರು."),
  bns="356", ipc="499, 500", other="", cog="Non-cognizable, bailable (complaint is filed before a Magistrate)",
  pun="Simple imprisonment up to 2 years, or fine, or community service, or both", doc="ncr",
  confuse="Truth is a defence; rude or insulting words alone may be 'insult', not defamation. The statement must reach a third person.",
  tip="Take screenshots / copies of the statement and note who saw it. A lawyer's notice often comes first.",
  qs=["s_publish", "s_platform", "s_relation", "s_evidence", "s_previous"]),

"rash_driving": dict(
  name=("Rash driving / road accident / hit-and-run", "लापरवाही से वाहन चलाना / सड़क दुर्घटना", "ಅಜಾಗರೂಕ ಚಾಲನೆ / ರಸ್ತೆ ಅಪಘಾತ"),
  sum=("A vehicle was driven rashly or negligently and caused an accident, injury or death.",
       "वाहन लापरवाही या तेज़ी से चलाया गया जिससे दुर्घटना, चोट या मौत हुई।",
       "ವಾಹನವನ್ನು ಅಜಾಗರೂಕತೆಯಿಂದ ಓಡಿಸಿ ಅಪಘಾತ, ಗಾಯ ಅಥವಾ ಸಾವು ಸಂಭವಿಸಿದೆ."),
  bns="281 (rash driving), 106(1) (death by negligence), 106(2) (hit-and-run), 125 (endangering life)", ipc="279, 304A, 337, 338", other="Motor Vehicles Act 1988 (insurance claim: MACT)",
  cog="Cognizable (s.281, 106); bailable for some", pun="s.281: up to 6 months; s.106(1): up to 5 years; hit-and-run: up to 10 years and fine", doc="fir",
  confuse="'Accident' isn't an offence by itself; rash or negligent driving is. For insurance you still need the FIR.",
  tip="Take the vehicle number, photos and the hospital MLC. Call 112 / 108 (ambulance).",
  qs=["s_vehicle2", "s_vehicle", "s_injury", "s_police_called", "s_cctv", "s_medical"]),

"online_harassment": dict(
  name=("Online harassment / sextortion / obscene content", "ऑनलाइन उत्पीड़न / ब्लैकमेल / अश्लील सामग्री", "ಆನ್‌ಲೈನ್ ಕಿರುಕುಳ / ಬ್ಲ್ಯಾಕ್‌ಮೇಲ್ / ಅಶ್ಲೀಲ ವಿಷಯ"),
  sum=("Someone is harassing, impersonating, blackmailing or sharing private/morphed content about you online.",
       "कोई ऑनलाइन आपको परेशान, ब्लैकमेल कर रहा है या आपकी निजी/एडिट की हुई सामग्री साझा कर रहा है।",
       "ಯಾರೋ ಆನ್‌ಲೈನ್‌ನಲ್ಲಿ ನಿಮಗೆ ಕಿರುಕುಳ, ಬ್ಲ್ಯಾಕ್‌ಮೇಲ್ ಮಾಡುತ್ತಿದ್ದಾರೆ ಅಥವಾ ನಿಮ್ಮ ಖಾಸಗಿ/ತಿರುಚಿದ ವಿಷಯವನ್ನು ಹಂಚುತ್ತಿದ್ದಾರೆ."),
  bns="78 (stalking), 79 (insulting modesty), 351 (threat), 356 (defamation)", ipc="354D, 509, 506", other="IT Act 2000 s.66C, 66E, 67, 67A",
  cog="Cognizable (most of these sections)", pun="Up to 3 years (BNS 78/79) and up to 3-7 years (IT Act 67/67A) with fine", doc="fir",
  confuse="'Cyber-bullying' is not a defined offence; the law treats it as stalking, threats, defamation or obscenity depending on the act.",
  tip="Do NOT delete anything. Report also at cybercrime.gov.in (and helpline 1930) and use platform report tools. StopNCII.org can help block intimate images.",
  qs=["s_platform", "s_evidence", "s_threat", "s_demand", "s_police_called", "s_relation"]),

"civil_dispute": dict(
  name=("Civil dispute (not a crime)", "दीवानी विवाद (अपराध नहीं)", "ನಾಗರಿಕ ವಿವಾದ (ಅಪರಾಧವಲ್ಲ)"),
  sum=("This looks like a money, contract, property or consumer disagreement. The police usually cannot register an FIR; you take it to a civil forum.",
       "यह पैसे, अनुबंध, संपत्ति या उपभोक्ता का विवाद लगता है। पुलिस आमतौर पर FIR दर्ज नहीं कर सकती; इसे दीवानी मंच पर ले जाएँ।",
       "ಇದು ಹಣ, ಒಪ್ಪಂದ, ಆಸ್ತಿ ಅಥವಾ ಗ್ರಾಹಕ ವಿವಾದದಂತೆ ಕಾಣುತ್ತದೆ. ಪೊಲೀಸರು ಸಾಮಾನ್ಯವಾಗಿ ಎಫ್‌ಐಆರ್ ದಾಖಲಿಸಲಾಗುವುದಿಲ್ಲ; ನಾಗರಿಕ ವೇದಿಕೆಗೆ ಹೋಗಿ."),
  bns="-", ipc="-", other="Civil law: Contract Act, Transfer of Property Act, Consumer Protection Act 2019, RERA, Rent Control law", cog="Not applicable", pun="Not applicable",
  doc="none",
  confuse="Not every wrong is a crime. If the other person lied from the start or used force/threats, it may become cheating or intimidation - the follow-up questions can't decide that for you.",
  tip="Options: send a legal notice, approach the District/State Consumer Commission (consumer matters), RERA Karnataka (builder delays), Rent Controller / civil court, or free legal aid via Karnataka State Legal Services Authority (NALSA helpline 15100).",
  qs=[]),
}

# ---------------------------------------------------------------- questions
# type: text | textarea | select | date | time | number
def Q(t, en, hi, kn, opts=None, req=False):
    d = dict(t=t, label=dict(en=en, hi=hi, kn=kn), req=req)
    if opts: d["opts"] = [dict(v=v, en=e, hi=h, kn=k) for v, e, h, k in opts]
    return d

GENDER = [("Male", "Male", "पुरुष", "ಪುರುಷ"), ("Female", "Female", "महिला", "ಮಹಿಳೆ"), ("Other", "Other", "अन्य", "ಇತರೆ")]
ACC = [("Unknown person(s)", "Unknown person(s)", "अज्ञात व्यक्ति", "ಅಪರಿಚಿತ ವ್ಯಕ್ತಿ(ಗಳು)"),
       ("Known to me", "Known to me", "मुझे ज्ञात", "ನನಗೆ ಪರಿಚಿತ"),
       ("Suspected", "Suspected", "संदिग्ध", "ಶಂಕಿತ")]

COMMON = [  # ids in display order
    "c_name", "c_father", "c_age", "c_gender", "c_occ", "c_addr", "c_phone",
    "i_date", "i_time", "i_place", "i_ps", "delay", "acc_known", "acc_details", "witness",
]

QUESTIONS = {
 # --- complainant & incident (common)
 "c_name":   Q("text", "Your full name", "आपका पूरा नाम", "ನಿಮ್ಮ ಪೂರ್ಣ ಹೆಸರು", req=True),
 "c_father": Q("text", "Father's / husband's name", "पिता / पति का नाम", "ತಂದೆ / ಪತಿಯ ಹೆಸರು"),
 "c_age":    Q("number", "Your age", "आपकी आयु", "ನಿಮ್ಮ ವಯಸ್ಸು"),
 "c_gender": Q("select", "Gender", "लिंग", "ಲಿಂಗ", GENDER),
 "c_occ":    Q("text", "Occupation", "व्यवसाय", "ವೃತ್ತಿ"),
 "c_addr":   Q("textarea", "Your full address in Bengaluru / Karnataka", "आपका पूरा पता (बेंगलुरु / कर्नाटक)", "ನಿಮ್ಮ ಪೂರ್ಣ ವಿಳಾಸ (ಬೆಂಗಳೂರು / ಕರ್ನಾಟಕ)", req=True),
 "c_phone":  Q("text", "Mobile number", "मोबाइल नंबर", "ಮೊಬೈಲ್ ಸಂಖ್ಯೆ", req=True),
 "i_date":   Q("date", "Date of the incident", "घटना की तारीख", "ಘಟನೆ ನಡೆದ ದಿನಾಂಕ", req=True),
 "i_time":   Q("time", "Approximate time of the incident", "घटना का अनुमानित समय", "ಘಟನೆಯ ಅಂದಾಜು ಸಮಯ"),
 "i_place":  Q("textarea", "Where exactly did it happen? (area, street, landmark)", "यह ठीक कहाँ हुआ? (इलाका, सड़क, लैंडमार्क)", "ಇದು ಎಲ್ಲಿ ನಡೆಯಿತು? (ಪ್ರದೇಶ, ರಸ್ತೆ, ಹೆಗ್ಗುರುತು)", req=True),
 "i_ps":     Q("text", "Nearest police station (if you know)", "निकटतम पुलिस थाना (यदि पता हो)", "ಹತ್ತಿರದ ಪೊಲೀಸ್ ಠಾಣೆ (ಗೊತ್ತಿದ್ದರೆ)"),
 "delay":    Q("textarea", "If you are reporting after more than a day, why the delay?", "यदि एक दिन से अधिक बाद रिपोर्ट कर रहे हैं, तो देरी क्यों हुई?", "ಒಂದು ದಿನಕ್ಕಿಂತ ಹೆಚ್ಚು ತಡವಾದರೆ ಕಾರಣವೇನು?"),
 "acc_known": Q("select", "Do you know who did it?", "क्या आप जानते हैं यह किसने किया?", "ಇದನ್ನು ಯಾರು ಮಾಡಿದರು ಎಂದು ಗೊತ್ತೇ?", ACC),
 "acc_details": Q("textarea", "Name / description of the person(s): looks, clothes, vehicle, phone no.", "व्यक्ति का नाम / हुलिया: चेहरा, कपड़े, वाहन, फोन नंबर", "ವ್ಯಕ್ತಿಯ ಹೆಸರು / ವಿವರಣೆ: ಮುಖ, ಬಟ್ಟೆ, ವಾಹನ, ಫೋನ್ ಸಂಖ್ಯೆ"),
 "witness":  Q("textarea", "Any witnesses? (names and phone numbers)", "कोई गवाह? (नाम और फोन नंबर)", "ಯಾರಾದರೂ ಸಾಕ್ಷಿಗಳಿದ್ದಾರೆಯೇ? (ಹೆಸರು, ಫೋನ್ ಸಂಖ್ಯೆ)"),

 # --- offence-specific bank
 "s_items":  Q("textarea", "List what was taken / damaged / involved, with approximate value of each (Rs)", "क्या लिया गया / क्षतिग्रस्त हुआ / शामिल है, हर एक का अनुमानित मूल्य (रु)", "ಯಾವುದು ಕಳುವಾಯಿತು / ಹಾನಿಯಾಯಿತು, ಪ್ರತಿಯೊಂದರ ಅಂದಾಜು ಮೌಲ್ಯ (ರೂ)"),
 "s_total":  Q("text", "Total approximate value / amount lost (Rs)", "कुल अनुमानित मूल्य / खोई राशि (रु)", "ಒಟ್ಟು ಅಂದಾಜು ಮೌಲ್ಯ / ಕಳೆದುಕೊಂಡ ಮೊತ್ತ (ರೂ)"),
 "s_weapon": Q("textarea", "Was any weapon or object used? Which one?", "क्या कोई हथियार या वस्तु इस्तेमाल हुई? कौन-सी?", "ಯಾವುದಾದರೂ ಆಯುಧ ಅಥವಾ ವಸ್ತು ಬಳಸಲಾಯಿತೇ? ಯಾವುದು?"),
 "s_injury": Q("textarea", "Describe any injuries and the hospital where you were treated", "चोटों का विवरण और जिस अस्पताल में इलाज हुआ", "ಗಾಯಗಳ ವಿವರ ಮತ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆದ ಆಸ್ಪತ್ರೆ"),
 "s_vehicle": Q("textarea", "Your vehicle: make, model, colour, registration number, engine/chassis no.", "आपका वाहन: कंपनी, मॉडल, रंग, पंजीकरण संख्या, इंजन/चेसिस नंबर", "ನಿಮ್ಮ ವಾಹನ: ಕಂಪನಿ, ಮಾಡೆಲ್, ಬಣ್ಣ, ನೋಂದಣಿ ಸಂಖ್ಯೆ, ಎಂಜಿನ್/ಚಾಸಿಸ್ ಸಂಖ್ಯೆ"),
 "s_vehicle2": Q("textarea", "The other vehicle involved: type, colour, registration number (even partial)", "शामिल दूसरा वाहन: प्रकार, रंग, पंजीकरण संख्या (अधूरी भी चलेगी)", "ಇನ್ನೊಂದು ವಾಹನ: ವಿಧ, ಬಣ್ಣ, ನೋಂದಣಿ ಸಂಖ್ಯೆ (ಭಾಗಶಃ ಇದ್ದರೂ ಸಾಕು)"),
 "s_txn":    Q("textarea", "Payment details: amount, date, mode (UPI/bank/cash), transaction ID, account number or UPI ID of the other party", "भुगतान विवरण: राशि, तारीख, माध्यम (UPI/बैंक/नकद), ट्रांज़ैक्शन ID, दूसरे पक्ष का खाता/UPI ID", "ಪಾವತಿ ವಿವರ: ಮೊತ್ತ, ದಿನಾಂಕ, ವಿಧಾನ (UPI/ಬ್ಯಾಂಕ್/ನಗದು), ವಹಿವಾಟು ಐಡಿ, ಇನ್ನೊಂದು ಕಡೆಯ ಖಾತೆ/UPI ಐಡಿ"),
 "s_platform": Q("textarea", "Which phone number / app / website / profile link did the other person use?", "दूसरे व्यक्ति ने कौन-सा फोन नंबर / ऐप / वेबसाइट / प्रोफ़ाइल लिंक इस्तेमाल किया?", "ಇನ್ನೊಬ್ಬರು ಯಾವ ಫೋನ್ ಸಂಖ್ಯೆ / ಆ್ಯಪ್ / ವೆಬ್‌ಸೈಟ್ / ಪ್ರೊಫೈಲ್ ಲಿಂಕ್ ಬಳಸಿದರು?"),
 "s_evidence": Q("textarea", "What proof do you have? (screenshots, photos, call records, messages, receipts)", "आपके पास क्या सबूत हैं? (स्क्रीनशॉट, फोटो, कॉल रिकॉर्ड, संदेश, रसीदें)", "ನಿಮ್ಮ ಬಳಿ ಯಾವ ಪುರಾವೆ ಇದೆ? (ಸ್ಕ್ರೀನ್‌ಶಾಟ್, ಫೋಟೋ, ಕರೆ ದಾಖಲೆ, ಸಂದೇಶ, ರಸೀದಿ)"),
 "s_cctv":   Q("text", "Is there any CCTV nearby (shop, building, junction)? Where?", "क्या आसपास कोई CCTV है (दुकान, इमारत, चौराहा)? कहाँ?", "ಹತ್ತಿರದಲ್ಲಿ ಸಿಸಿಟಿವಿ ಇದೆಯೇ (ಅಂಗಡಿ, ಕಟ್ಟಡ, ಜಂಕ್ಷನ್)? ಎಲ್ಲಿ?"),
 "s_relation": Q("text", "Your relationship with the other person (stranger / neighbour / relative / employer ...)", "दूसरे व्यक्ति से आपका संबंध (अजनबी / पड़ोसी / रिश्तेदार / मालिक ...)", "ಇನ್ನೊಬ್ಬರೊಂದಿಗೆ ನಿಮ್ಮ ಸಂಬಂಧ (ಅಪರಿಚಿತ / ನೆರೆಯವರು / ಸಂಬಂಧಿ / ಮಾಲೀಕ ...)"),
 "s_threat": Q("textarea", "What exactly was said or done? (words, gestures, repeated how often)", "ठीक क्या कहा या किया गया? (शब्द, इशारे, कितनी बार)", "ಏನು ಹೇಳಿದರು ಅಥವಾ ಮಾಡಿದರು? (ಮಾತುಗಳು, ಸನ್ನೆ, ಎಷ್ಟು ಬಾರಿ)"),
 "s_entry":  Q("textarea", "How did the person enter? (door/window forced, lock broken, key used) and what was found disturbed?", "व्यक्ति कैसे अंदर आया? (दरवाज़ा/खिड़की तोड़ी, ताला टूटा, चाबी) और क्या बिखरा मिला?", "ಒಳಗೆ ಹೇಗೆ ಬಂದರು? (ಬಾಗಿಲು/ಕಿಟಕಿ ಮುರಿತ, ಬೀಗ ಮುರಿತ, ಕೀಲಿ) ಮತ್ತು ಏನು ಚೆಲ್ಲಾಪಿಲ್ಲಿಯಾಗಿತ್ತು?"),
 "s_lastseen": Q("textarea", "When and where did you last see the item / person?", "आपने वस्तु / व्यक्ति को आखिरी बार कब और कहाँ देखा?", "ವಸ್ತು / ವ್ಯಕ್ತಿಯನ್ನು ಕೊನೆಯ ಬಾರಿ ಯಾವಾಗ ಮತ್ತು ಎಲ್ಲಿ ನೋಡಿದಿರಿ?"),
 "s_age":    Q("text", "Age of the affected person (victim / missing / deceased). Mention if under 18", "प्रभावित व्यक्ति की आयु (पीड़ित / लापता / मृतक)। 18 से कम हो तो बताएँ", "ಬಾಧಿತ ವ್ಯಕ್ತಿಯ ವಯಸ್ಸು (ಸಂತ್ರಸ್ತ / ಕಾಣೆಯಾದ / ಮೃತ). 18ಕ್ಕಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ ತಿಳಿಸಿ"),
 "s_missing_desc": Q("textarea", "Description: height, build, complexion, clothes, marks, phone number, medical conditions", "हुलिया: कद, शरीर, रंग, कपड़े, निशान, फोन नंबर, बीमारी", "ವಿವರಣೆ: ಎತ್ತರ, ಮೈಕಟ್ಟು, ಬಣ್ಣ, ಬಟ್ಟೆ, ಗುರುತು, ಫೋನ್ ಸಂಖ್ಯೆ, ಆರೋಗ್ಯ ಸ್ಥಿತಿ"),
 "s_marriage": Q("textarea", "Date of marriage and a summary of the harassment / dowry demands", "विवाह की तारीख और उत्पीड़न / दहेज माँग का सार", "ಮದುವೆಯ ದಿನಾಂಕ ಮತ್ತು ಕಿರುಕುಳ / ವರದಕ್ಷಿಣೆ ಬೇಡಿಕೆಯ ಸಾರಾಂಶ"),
 "s_children": Q("text", "Are there children? Their ages and who they are living with now", "क्या बच्चे हैं? उनकी आयु और अभी वे किसके साथ रहते हैं", "ಮಕ್ಕಳಿದ್ದಾರೆಯೇ? ಅವರ ವಯಸ್ಸು ಮತ್ತು ಈಗ ಯಾರ ಜೊತೆ ಇದ್ದಾರೆ"),
 "s_ids":    Q("textarea", "Identifying numbers: phone IMEI, chassis/engine no., card / account / document numbers", "पहचान संख्याएँ: फोन IMEI, चेसिस/इंजन नं., कार्ड / खाता / दस्तावेज़ नंबर", "ಗುರುತಿನ ಸಂಖ್ಯೆಗಳು: ಫೋನ್ IMEI, ಚಾಸಿಸ್/ಎಂಜಿನ್ ಸಂ., ಕಾರ್ಡ್ / ಖಾತೆ / ದಾಖಲೆ ಸಂಖ್ಯೆ"),
 "s_cheque": Q("textarea", "Cheque number, amount, bank, date of return memo, and date legal notice was sent", "चेक नंबर, राशि, बैंक, रिटर्न मेमो की तारीख, कानूनी नोटिस की तारीख", "ಚೆಕ್ ಸಂಖ್ಯೆ, ಮೊತ್ತ, ಬ್ಯಾಂಕ್, ರಿಟರ್ನ್ ಮೆಮೊ ದಿನಾಂಕ, ಕಾನೂನು ನೋಟಿಸ್ ಕಳುಹಿಸಿದ ದಿನಾಂಕ"),
 "s_publish": Q("textarea", "Where and when was the false statement made / published, and who saw it?", "झूठा बयान कहाँ और कब दिया / प्रकाशित हुआ, और किसने देखा?", "ಸುಳ್ಳು ಹೇಳಿಕೆ ಎಲ್ಲಿ ಮತ್ತು ಯಾವಾಗ ನೀಡಲಾಯಿತು / ಪ್ರಕಟವಾಯಿತು, ಯಾರು ನೋಡಿದರು?"),
 "s_count":  Q("text", "How many persons were involved?", "कितने लोग शामिल थे?", "ಎಷ್ಟು ಜನರು ಭಾಗಿಯಾಗಿದ್ದರು?"),
 "s_police_called": Q("text", "Have you already informed 112 / any police station / bank? Give reference numbers", "क्या आपने पहले ही 112 / किसी थाने / बैंक को बताया? संदर्भ संख्या दें", "ಈಗಾಗಲೇ 112 / ಯಾವುದೇ ಠಾಣೆ / ಬ್ಯಾಂಕ್‌ಗೆ ತಿಳಿಸಿದ್ದೀರಾ? ಉಲ್ಲೇಖ ಸಂಖ್ಯೆ ನೀಡಿ"),
 "s_medical": Q("text", "Has a medical examination been done? Where and when?", "क्या मेडिकल जांच हुई? कहाँ और कब?", "ವೈದ್ಯಕೀಯ ಪರೀಕ್ಷೆ ಆಗಿದೆಯೇ? ಎಲ್ಲಿ ಮತ್ತು ಯಾವಾಗ?"),
 "s_demand": Q("textarea", "What was demanded (money / other) and how was it communicated?", "क्या माँगा गया (पैसे / अन्य) और कैसे बताया गया?", "ಏನನ್ನು ಬೇಡಿಕೆ ಇಟ್ಟರು (ಹಣ / ಇತರೆ) ಮತ್ತು ಹೇಗೆ ತಿಳಿಸಿದರು?"),
 "s_agreement": Q("textarea", "Any written agreement, receipt, invoice or proof of payment? Describe", "कोई लिखित समझौता, रसीद, बिल या भुगतान का सबूत? बताएँ", "ಲಿಖಿತ ಒಪ್ಪಂದ, ರಸೀದಿ, ಬಿಲ್ ಅಥವಾ ಪಾವತಿಯ ಪುರಾವೆ ಇದೆಯೇ? ವಿವರಿಸಿ"),
 "s_transport": Q("text", "If in a bus / metro / auto: route, number, time", "यदि बस / मेट्रो / ऑटो में: रूट, नंबर, समय", "ಬಸ್ / ಮೆಟ್ರೋ / ಆಟೋದಲ್ಲಿ ಆಗಿದ್ದರೆ: ಮಾರ್ಗ, ಸಂಖ್ಯೆ, ಸಮಯ"),
 "s_escape": Q("text", "Which direction / in what vehicle did they escape?", "वे किस दिशा में / किस वाहन में भागे?", "ಅವರು ಯಾವ ದಿಕ್ಕಿನಲ್ಲಿ / ಯಾವ ವಾಹನದಲ್ಲಿ ಪರಾರಿಯಾದರು?"),
 "s_property": Q("textarea", "Property / document details: address, survey no., document name & number", "संपत्ति / दस्तावेज़ का विवरण: पता, सर्वे नं., दस्तावेज़ का नाम व नंबर", "ಆಸ್ತಿ / ದಾಖಲೆ ವಿವರ: ವಿಳಾಸ, ಸರ್ವೆ ಸಂ., ದಾಖಲೆಯ ಹೆಸರು ಮತ್ತು ಸಂಖ್ಯೆ"),
 "s_docs":   Q("textarea", "Which document / signature was forged? Where was it used and when did you find out?", "कौन-सा दस्तावेज़ / हस्ताक्षर जाली है? कहाँ इस्तेमाल हुआ और कब पता चला?", "ಯಾವ ದಾಖಲೆ / ಸಹಿ ನಕಲಿ? ಎಲ್ಲಿ ಬಳಸಲಾಯಿತು ಮತ್ತು ನಿಮಗೆ ಯಾವಾಗ ತಿಳಿಯಿತು?"),
 "s_previous": Q("textarea", "Any earlier complaint to police or any authority about this? Details", "इस बारे में पहले पुलिस या किसी प्राधिकरण को शिकायत दी है? विवरण", "ಈ ಬಗ್ಗೆ ಹಿಂದೆ ಪೊಲೀಸ್ ಅಥವಾ ಯಾವುದೇ ಪ್ರಾಧಿಕಾರಕ್ಕೆ ದೂರು ನೀಡಿದ್ದೀರಾ? ವಿವರ"),
 "s_duration": Q("text", "For how long and where were you kept?", "आपको कितनी देर और कहाँ रखा गया?", "ನಿಮ್ಮನ್ನು ಎಷ್ಟು ಹೊತ್ತು ಮತ್ತು ಎಲ್ಲಿ ಇರಿಸಲಾಯಿತು?"),
}

# which common questions to keep for each doc type
DOC_COMMON = {
    "fir": COMMON, "ncr": COMMON,
    "lost": ["c_name", "c_father", "c_age", "c_gender", "c_occ", "c_addr", "c_phone", "i_date", "i_time", "i_place", "i_ps"],
    "missing": ["c_name", "c_father", "c_age", "c_gender", "c_occ", "c_addr", "c_phone", "i_date", "i_time", "i_place", "i_ps", "delay", "witness"],
}

HELPLINES = "Emergency 112 · Women 181 / 1091 · Child 1098 · Cyber fraud 1930 (cybercrime.gov.in) · Legal aid (NALSA) 15100"


def questions_for(offence_ids, lang="en", cap_specific=8):
    """Return the ordered question list for one or more offences (first = primary)."""
    primary = OFFENCES[offence_ids[0]]
    doc = primary["doc"]
    if doc == "none":
        return []
    ids = list(DOC_COMMON[doc])
    spec = []
    for oid in offence_ids:
        for q in OFFENCES[oid]["qs"]:
            if q not in spec: spec.append(q)
    ids += spec[:cap_specific]
    if doc in ("lost", "missing"):
        ids = [i for i in ids if i not in ("acc_known", "acc_details")]
    out = []
    for qid in ids:
        q = QUESTIONS[qid]
        item = dict(id=qid, type=q["t"], label=q["label"].get(lang) or q["label"]["en"], req=q["req"])
        if "opts" in q:
            item["opts"] = [dict(value=o["v"], label=o.get(lang) or o["en"]) for o in q["opts"]]
        out.append(item)
    return out


def offence_view(oid, lang="en"):
    o = OFFENCES[oid]; i = {"en": 0, "hi": 1, "kn": 2}[lang]
    return dict(id=oid, name=o["name"][i], name_en=o["name"][0], summary=o["sum"][i], bns=o["bns"], ipc=o["ipc"],
                other=o["other"], cog=o["cog"], pun=o["pun"], doc=o["doc"], confuse=o["confuse"], tip=o["tip"])
