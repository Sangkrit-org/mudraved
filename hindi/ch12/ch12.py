# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 12 : डिजिटल हस्ताक्षर : गणित की मुहर
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch12.py


# ---------- 12.3 Python में हस्ताक्षर ----------

import hashlib

def sha(paath):
    return hashlib.sha256(paath.encode("utf-8")).hexdigest()

def kunji_yugal(p, q, e=65537):
    n = p * q
    d = pow(e, -1, (p - 1) * (q - 1))
    return (e, n), (d, n)

def hash_ank(sandesh, n):
    """सन्देश के SHA-256 हैश को n से छोटी सङ्ख्या बनाओ"""
    return int(sha(sandesh), 16) % n

def hastakshar(sandesh, niji):
    d, n = niji
    return pow(hash_ank(sandesh, n), d, n)

def jaancho(sandesh, s, sarvajanik):
    e, n = sarvajanik
    return pow(s, e, n) == hash_ank(sandesh, n)

rashmi_pub, rashmi_priv = kunji_yugal(104729, 1299709)
print("रश्मि की सार्वजनिक कुञ्जी :", rashmi_pub)

sandesh = "रश्मि ने अम्मा को 40 दिये"
s = hastakshar(sandesh, rashmi_priv)
print("हस्ताक्षर :", s)
print("जाँच :", jaancho(sandesh, s, rashmi_pub))


# ---------- 12.4 धोखे की तीन कोशिशें ----------

# 1. सन्देश बदल दो, हस्ताक्षर वही रखो
badla = "रश्मि ने अम्मा को 400 दिये"
print("बदला सन्देश :", jaancho(badla, s, rashmi_pub))

# 2. रोहण अपनी कुञ्जी से रश्मि के नाम का सन्देश बनाये
rohan_pub, rohan_priv = kunji_yugal(15485863, 32452843)
nakli = "रश्मि ने रोहण को 500 दिये"
s_nakli = hastakshar(nakli, rohan_priv)
print("रोहण की कुञ्जी से, रश्मि के नाम पर :", jaancho(nakli, s_nakli, rashmi_pub))

# 3. हस्ताक्षर में एक अङ्क बदल दो
print("बदला हस्ताक्षर :", jaancho(sandesh, s + 1, rashmi_pub))


# ---------- 12.5 हस्ताक्षर वाली बही ----------

import json

khate = {"रश्मि": rashmi_pub, "रोहण": rohan_pub}
shesh = {rashmi_pub: 500, rohan_pub: 300}

def lenden_banao(kaun_pub, kise_pub, rashi, niji):
    vivaran = json.dumps([kaun_pub, kise_pub, rashi])
    return {"vivaran": vivaran, "hastakshar": hastakshar(vivaran, niji)}

def lenden_lagao(ld):
    kaun, kise, rashi = json.loads(ld["vivaran"])
    kaun, kise = tuple(kaun), tuple(kise)
    if not jaancho(ld["vivaran"], ld["hastakshar"], kaun):
        return "अस्वीकृत : हस्ताक्षर ग़लत"
    if rashi <= 0 or shesh.get(kaun, 0) < rashi:
        return "अस्वीकृत : राशि या शेष"
    shesh[kaun] -= rashi
    shesh[kise] = shesh.get(kise, 0) + rashi
    return "स्वीकृत"

# रश्मि सच में रोहण को 100 भेजे
ld1 = lenden_banao(rashmi_pub, rohan_pub, 100, rashmi_priv)
print(lenden_lagao(ld1))

# रोहण, रश्मि के खाते से अपने नाम 300 लिखने की कोशिश करे
ld2 = lenden_banao(rashmi_pub, rohan_pub, 300, rohan_priv)
print(lenden_lagao(ld2))

print("रश्मि :", shesh[rashmi_pub], " रोहण :", shesh[rohan_pub])
