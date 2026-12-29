# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 9 : Python पुनरावलोकन और पहला बहीखाता
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch09.py


# ---------- 9.2 आवश्यक Python, दस मिनट में ----------

# चर (variable) : एक नाम, जिसमें मान रखा जाता है
naam = "रश्मि"          # पाठ (string)
umr = 15                # पूर्णाङ्क (int)
dar = 0.07              # दशमलव सङ्ख्या (float)

# सूची (list) : क्रम से रखे मान
phal = ["आम", "केला", "अमरूद"]
phal.append("सेब")       # अन्त में जोड़ो

# शब्दकोश (dict) : नाम से मान
bhav = {"आम": 80, "केला": 40}
bhav["सेब"] = 120

print(naam, umr)
print(phal, len(phal))
print(bhav["आम"], bhav.get("अनार", 0))   # जो नहीं है, उसके लिए 0

def chakravriddhi(mool, dar, varsh):
    """मूल पर चक्रवृद्धि ब्याज से कुल राशि"""
    return mool * (1 + dar) ** varsh

for v in [1, 2, 3, 10]:
    rashi = chakravriddhi(10000, 0.07, v)
    print(f"{v:>2} वर्ष : {rashi:,.2f}")

if chakravriddhi(10000, 0.07, 10) > 19000:
    print("10 वर्ष में राशि लगभग दुगुनी")


# ---------- 9.3 पहला बहीखाता ----------

bahi = {"रश्मि": 500, "अग्नि": 300, "अम्मा": 0}

def bhejo(bahi, kaun, kise, rashi):
    """kaun से kise को rashi भेजो, यदि नियम अनुमति दें"""
    if rashi <= 0:
        return "अस्वीकृत : राशि शून्य से अधिक होनी चाहिए"
    if bahi.get(kaun, 0) < rashi:
        return "अस्वीकृत : शेष पर्याप्त नहीं"
    bahi[kaun] = bahi[kaun] - rashi
    bahi[kise] = bahi.get(kise, 0) + rashi
    return "स्वीकृत"

print(bhejo(bahi, "रश्मि", "अम्मा", 40))
print(bhejo(bahi, "अग्नि", "रश्मि", 1000))
print(bhejo(bahi, "अग्नि", "रश्मि", -50))
print(bahi)


# ---------- 9.4 पत्रिका : हर लेन-देन का इतिहास ----------

patrika = [
    ("आरम्भ", "रश्मि", 500),
    ("आरम्भ", "अग्नि", 300),
    ("रश्मि", "अम्मा", 40),
    ("अग्नि", "रश्मि", 100),
    ("अम्मा", "अग्नि", 15),
]

def shesh_nikalo(patrika):
    shesh = {}
    for kaun, kise, rashi in patrika:
        if kaun != "आरम्भ":
            shesh[kaun] = shesh.get(kaun, 0) - rashi
        shesh[kise] = shesh.get(kise, 0) + rashi
    return shesh

print(shesh_nikalo(patrika))


# ---------- 9.5 पत्रिका में नियम की जाँच ----------

def jaancho(patrika):
    shesh = {}
    for kram, (kaun, kise, rashi) in enumerate(patrika, start=1):
        if rashi <= 0:
            return f"पङ्क्ति {kram} अमान्य : राशि {rashi}"
        if kaun != "आरम्भ":
            if shesh.get(kaun, 0) < rashi:
                return f"पङ्क्ति {kram} अमान्य : {kaun} का शेष कम"
            shesh[kaun] = shesh[kaun] - rashi
        shesh[kise] = shesh.get(kise, 0) + rashi
    return "पूरी पत्रिका मान्य", shesh

print(jaancho(patrika))

# कोई चुपके से एक पङ्क्ति जोड़ दे : अम्मा ने 1000 दिये!
nakli = patrika + [("अम्मा", "अग्नि", 1000)]
print(jaancho(nakli))


# ---------- 9.6 सन्तुलन की जाँच : दादा जी का तीसरा नियम ----------

def kul_dhan(shesh):
    return sum(shesh.values())

parinam, shesh = jaancho(patrika)
arambh = sum(r for kaun, kise, r in patrika if kaun == "आरम्भ")
print("आरम्भिक पूँजी :", arambh)
print("सब के शेष का जोड़ :", kul_dhan(shesh))
print("सन्तुलित?", arambh == kul_dhan(shesh))
