# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 20 : स्मार्ट-कॉण्ट्रैक्ट : प्रोग्राम जो धन सँभाले
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch20.py


# ---------- 20.3 Python में अमानत-कॉण्ट्रैक्ट ----------

class Amanat:
    """खिलौना अमानत-कॉण्ट्रैक्ट : नियम कोड में, सब के लिए खुले"""

    def __init__(self, kharidar, vikreta, rashi, antim_block):
        self.kharidar, self.vikreta = kharidar, vikreta
        self.rashi, self.antim_block = rashi, antim_block
        self.avastha = "प्रतीक्षा"
        self.shesh = 0

    def jama(self, kaun, rashi):
        if kaun != self.kharidar or self.avastha != "प्रतीक्षा" or rashi != self.rashi:
            return "अस्वीकृत"
        self.shesh, self.avastha = rashi, "जमा"
        return f"{rashi} जमा; अब कॉण्ट्रैक्ट के पास"

    def prapti_pushti(self, kaun, bahi):
        # माल मिलने की पुष्टि केवल ख़रीदार कर सकता है
        if kaun != self.kharidar or self.avastha != "जमा":
            return "अस्वीकृत"
        bahi[self.vikreta] = bahi.get(self.vikreta, 0) + self.shesh
        self.shesh, self.avastha = 0, "पूर्ण"
        return "विक्रेता को भुगतान हुआ"

    def vapas(self, kaun, bahi, abhi_block):
        # समय-सीमा बीतने पर ख़रीदार अपना पैसा वापस ले सकता है
        if kaun != self.kharidar or self.avastha != "जमा" or abhi_block <= self.antim_block:
            return "अस्वीकृत"
        bahi[self.kharidar] = bahi.get(self.kharidar, 0) + self.shesh
        self.shesh, self.avastha = 0, "वापस"
        return "ख़रीदार को वापस"

bahi = {"ग्राहक": 0, "अम्मा": 0}
k = Amanat("ग्राहक", "अम्मा", 8000, antim_block=1200)
print(k.jama("ग्राहक", 8000))
print("अम्मा स्वयं पुष्टि करे :", k.prapti_pushti("अम्मा", bahi))
print("समय से पहले वापसी :", k.vapas("ग्राहक", bahi, abhi_block=1100))
print("ग्राहक पुष्टि करे :", k.prapti_pushti("ग्राहक", bahi))
print(k.avastha, bahi)


# ---------- 20.4 Python में एक छोटा टोकन ----------

class Token:
    def __init__(self, naam, kul, swami):
        self.naam = naam
        self.bahi = {swami: kul}     # आरम्भ में सारे टोकन बनाने वाले के पास
        self.swami = swami

    def shesh(self, kaun):
        return self.bahi.get(kaun, 0)

    def bhejo(self, kaun, kise, rashi):
        if rashi <= 0 or self.shesh(kaun) < rashi:
            return False
        self.bahi[kaun] -= rashi
        self.bahi[kise] = self.shesh(kise) + rashi
        return True

    def aur_banao(self, kaun, rashi):
        # केवल स्वामी नये टोकन बना सकता है
        if kaun != self.swami:
            return False
        self.bahi[kaun] = self.shesh(kaun) + rashi
        return True

t = Token("कौड़ी-टोकन", 1000, "अग्नि")
t.bhejo("अग्नि", "रश्मि", 300)
print("रश्मि :", t.shesh("रश्मि"), " अग्नि :", t.shesh("अग्नि"))
print("रश्मि नये बनाये?", t.aur_banao("रश्मि", 10**6))
print("अग्नि नये बनाये?", t.aur_banao("अग्नि", 10**6))
print("कुल टोकन :", sum(t.bahi.values()))
