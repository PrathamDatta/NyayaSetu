# Extra TRAINING-only phrases: victim is another person (friend / family) or the text mixes in third-person wording.
# Held-out test phrases are unchanged.
PC = {
"theft": dict(
 en=["My friend's {o} was stolen from his bag in the bus.", "Someone stole my mother's {o} at the market.", "My brother's {o} got stolen at the railway station when he was not looking."],
 hi=["मेरे दोस्त का {o} बस में उसके बैग से चोरी हो गया।"], kn=["ನನ್ನ ಸ್ನೇಹಿತನ {o} ಬಸ್‌ನಲ್ಲಿ ಕಳ್ಳತನವಾಗಿದೆ."]),
"snatching": dict(
 en=["A man on a bike snatched my friend's gold chain on the road.", "Two guys grabbed my sister's phone from her hand and sped off.", "My mother's mangalsutra was snatched by a bike rider near the temple.", "Someone snatched my gold jewellery while I was walking and rode away."],
 hi=["बाइक सवार ने मेरी दोस्त की सोने की चेन सड़क पर झपट ली।"], kn=["ಬೈಕ್ ಸವಾರ ನನ್ನ ಸ್ನೇಹಿತೆಯ ಚಿನ್ನದ ಸರ ರಸ್ತೆಯಲ್ಲಿ ಕಿತ್ತುಕೊಂಡ."]),
"robbery": dict(
 en=["They threatened my friend with a knife and took his wallet and phone.", "Men beat up my brother and robbed his bag and cash at night.", "The gang pointed a gun at my father and took his money."],
 hi=["उन्होंने मेरे दोस्त को चाकू दिखाकर उसका फोन और पर्स छीन लिया।"], kn=["ಅವರು ನನ್ನ ಸ್ನೇಹಿತನಿಗೆ ಚಾಕು ತೋರಿಸಿ ಅವನ ಫೋನ್ ಮತ್ತು ಪರ್ಸ್ ಕಿತ್ತುಕೊಂಡರು."]),
"hurt": dict(
 en=["My friend was slapped and punched by a man during an argument and has bruises.", "A man hit my brother with his hand and kicked him, he has swelling.", "They beat my cousin with fists on the road, only minor injuries."],
 hi=["बहस में किसी ने मेरे दोस्त को थप्पड़ और मुक्के मारे, चोट के निशान हैं।"], kn=["ವಾಗ್ವಾದದಲ್ಲಿ ಯಾರೋ ನನ್ನ ಸ್ನೇಹಿತನಿಗೆ ಕಪಾಳಕ್ಕೆ ಹೊಡೆದು ಗುದ್ದಿದರು, ಗಾಯವಾಗಿದೆ."]),
"grievous_hurt": dict(
 en=["My friend got stabbed with a knife and is in the hospital with deep wounds.", "A man hit my brother with an iron rod and his arm is fractured.", "My friend was stabbed in the stomach and needed surgery but he survived.", "Someone attacked my cousin with a blade and he needed many stitches.", "The same man stabbed my friend and he is badly injured."],
 hi=["मेरे दोस्त को चाकू मार दिया गया, गहरे घाव हैं और वह अस्पताल में भर्ती है।"], kn=["ನನ್ನ ಸ್ನೇಹಿತನಿಗೆ ಚಾಕುವಿನಿಂದ ಇರಿದರು, ಆಳವಾದ ಗಾಯಗಳಾಗಿ ಆಸ್ಪತ್ರೆಯಲ್ಲಿದ್ದಾನೆ."]),
"attempt_murder": dict(
 en=["Someone tried to kill my friend by shooting at him but he escaped.", "They tried to run over my brother with a car to kill him.", "A man tried to strangle my sister and said he would finish her."],
 hi=["किसी ने मेरे दोस्त पर गोली चलाकर उसे मारने की कोशिश की, वह बच गया।"], kn=["ಯಾರೋ ನನ್ನ ಸ್ನೇಹಿತನ ಮೇಲೆ ಗುಂಡು ಹಾರಿಸಿ ಕೊಲ್ಲಲು ಪ್ರಯತ್ನಿಸಿದರು, ಅವನು ತಪ್ಪಿಸಿಕೊಂಡ."]),
}

# ---- short single-incident clauses (what a clause looks like after a long story is split)
_SHORT = {
 "theft": (["My wallet was stolen.", "Someone stole my phone."], ["मेरा पर्स चोरी हो गया।", "मेरा फोन किसी ने चुरा लिया।"], ["ನನ್ನ ಪರ್ಸ್ ಕಳ್ಳತನವಾಗಿದೆ.", "ನನ್ನ ಫೋನ್ ಯಾರೋ ಕದ್ದರು."]),
 "snatching": (["My jewellery got snatched.", "My chain was snatched by a biker."], ["मेरे गहने छीन लिए गए।", "मेरी चेन झपटकर भाग गए।", "मेरी चेन छीन ली गई।"], ["ನನ್ನ ಒಡವೆ ಕಿತ್ತುಕೊಂಡರು.", "ನನ್ನ ಸರ ಕಿತ್ತುಕೊಂಡು ಓಡಿದರು."]),
 "robbery": (["They robbed me at knifepoint.", "He threatened me and took all my money."], ["चाकू दिखाकर पैसे छीन लिए।", "मुझे धमकाकर सारा सामान लूट लिया।"], ["ಚಾಕು ತೋರಿಸಿ ಹಣ ಕಿತ್ತುಕೊಂಡರು.", "ಬೆದರಿಸಿ ನನ್ನ ವಸ್ತುಗಳನ್ನು ದೋಚಿದರು."]),
 "hurt": (["He slapped me hard.", "They beat me and I have bruises."], ["उसने मुझे थप्पड़ मारा।", "मुझे मारा और चोट लगी।"], ["ಅವನು ನನಗೆ ಕಪಾಳಕ್ಕೆ ಹೊಡೆದ.", "ನನಗೆ ಹೊಡೆದು ಗಾಯ ಮಾಡಿದರು."]),
 "grievous_hurt": (["My friend got stabbed.", "He was stabbed and is in hospital."], ["मेरे दोस्त को चाकू मार दिया गया।", "उसका हाथ टूट गया, अस्पताल में भर्ती है।"], ["ನನ್ನ ಸ್ನೇಹಿತನಿಗೆ ಚಾಕುವಿನಿಂದ ಇರಿದರು.", "ಅವನ ಕೈ ಮುರಿದಿದೆ, ಆಸ್ಪತ್ರೆಯಲ್ಲಿದ್ದಾನೆ."]),
 "attempt_murder": (["He tried to kill me.", "They tried to murder my brother."], ["उसने मुझे जान से मारने की कोशिश की।"], ["ಅವನು ನನ್ನನ್ನು ಕೊಲ್ಲಲು ಪ್ರಯತ್ನಿಸಿದ."]),
 "murder": (["He was stabbed to death.", "My brother was murdered."], ["उसे चाकू मारकर मार डाला गया।", "उसकी हत्या कर दी गई।"], ["ಅವನನ್ನು ಇರಿದು ಕೊಂದರು.", "ಅವನ ಕೊಲೆ ಮಾಡಲಾಗಿದೆ."]),
 "cheating": (["He took my money and cheated me."], ["उसने पैसे लेकर धोखा दिया।"], ["ಹಣ ಪಡೆದು ಮೋಸ ಮಾಡಿದ."]),
 "cyber_fraud": (["I lost money after sharing my OTP."], ["ओटीपी देते ही खाते से पैसे कट गए।"], ["ಒಟಿಪಿ ಕೊಟ್ಟ ತಕ್ಷಣ ಖಾತೆಯಿಂದ ಹಣ ಹೋಯಿತು."]),
 "vehicle_theft": (["My bike was stolen.", "My scooter is missing from the parking."], ["मेरी बाइक चोरी हो गई।"], ["ನನ್ನ ಬೈಕ್ ಕಳ್ಳತನವಾಗಿದೆ."]),
 "burglary": (["Thieves broke into my house."], ["घर का ताला तोड़कर चोरी हुई।"], ["ಮನೆಯ ಬೀಗ ಮುರಿದು ಕಳ್ಳತನವಾಗಿದೆ."]),
 "intimidation": (["He threatened to kill me."], ["उसने जान से मारने की धमकी दी।"], ["ಅವನು ಕೊಲ್ಲುವ ಬೆದರಿಕೆ ಹಾಕಿದ."]),
}
for _lab,(_en,_hi,_kn) in _SHORT.items():
    PC.setdefault(_lab, dict(en=[], hi=[], kn=[]))
    PC[_lab]['en'] = PC[_lab]['en'] + _en
    PC[_lab]['hi'] = PC[_lab]['hi'] + _hi
    PC[_lab]['kn'] = PC[_lab]['kn'] + _kn
