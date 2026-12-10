# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 18 : बटुआ : पता, कुञ्जी और बीज-शब्द
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch18.py


# ---------- 18.2 पते में जाँच-अङ्क ----------

import hashlib

def sha(paath):
    return hashlib.sha256(paath.encode("utf-8")).hexdigest()

LIPI = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"   # 58 चिह्न

def base58(sankhya):
    akshar = ""
    while sankhya > 0:
        sankhya, shesh = divmod(sankhya, 58)
        akshar = LIPI[shesh] + akshar
    return akshar or "1"

def pata_banao(pub):
    mool = sha(str(pub))[:40]                 # सार्वजनिक कुञ्जी का हैश (20 बाइट)
    jaanch = sha(mool)[:8]                    # जाँच-अङ्क (4 बाइट)
    return "M" + base58(int(mool + jaanch, 16))   # "M" : हमारी मुद्रावेद-मुद्रा

def pata_jaancho(pata):
    sankhya = 0
    for ch in pata[1:]:
        if ch not in LIPI:
            return False
        sankhya = sankhya * 58 + LIPI.index(ch)
    hx = f"{sankhya:048x}"
    return sha(hx[:40])[:8] == hx[40:]

pata = pata_banao((65537, 136117223861))
print("पता :", pata)
print("सही पता मान्य?", pata_jaancho(pata))
galat = pata[:10] + ("b" if pata[10] != "b" else "c") + pata[11:]
print("एक अक्षर बदला :", galat)
print("ग़लत पता मान्य?", pata_jaancho(galat))


# ---------- 18.4 खिलौना-बटुआ : शब्दों से कुञ्जी तक ----------

import random

SHABD = ["कमल", "गङ्गा", "हिमालय", "दीपक", "कौड़ी", "मोर", "आम", "वीणा",
         "चन्दन", "तारा", "नदी", "पर्वत", "सूर्य", "चन्द्र", "वन", "सागर"]

def shabd_banao(beej_ank, ginti=12):
    # beej_ank के 4-4 बिट से एक-एक शब्द
    return [SHABD[(beej_ank >> (4 * i)) & 15] for i in range(ginti)]

# असली बटुए में : import secrets; secrets.randbits(48)
# यहाँ परिणाम सब के लिए एक-सा रहे, इसलिए तय "बीज" वाला random
yantra = random.Random(2026)
betartib = yantra.getrandbits(48)
shabd = shabd_banao(betartib)
print("बीज-शब्द :", " ".join(shabd))

def beej_banao(shabd, paaswaakya=""):
    vakya = " ".join(shabd).encode("utf-8")
    namak = ("mnemonic" + paaswaakya).encode("utf-8")     # BIP-39 जैसा "नमक"
    return hashlib.pbkdf2_hmac("sha512", vakya, namak, 2048)

beej = beej_banao(shabd)
print("बीज (पहले 16 अङ्क) :", beej.hex()[:16], "...", len(beej), "बाइट")

def abhajya(n):
    if n < 2:
        return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def agla_abhajya(n):
    while not abhajya(n):
        n += 1
    return n

def kunji_beej_se(beej, kram):
    """बीज और क्रमाङ्क से एक कुञ्जी-युगल : हर क्रमाङ्क की अलग कुञ्जी"""
    h = hashlib.sha256(beej + kram.to_bytes(4, "big")).digest()
    p = agla_abhajya(int.from_bytes(h[:8], "big") | (1 << 63))
    q = agla_abhajya(int.from_bytes(h[8:16], "big") | (1 << 63))
    e = 65537
    return (e, p * q), (pow(e, -1, (p - 1) * (q - 1)), p * q)

for kram in range(3):
    pub, priv = kunji_beej_se(beej, kram)
    print(f"कुञ्जी {kram} का पता :", pata_banao(pub))

# फ़ोन खो गया! पर काग़ज़ पर लिखे बीज-शब्द सुरक्षित हैं
naya_beej = beej_banao(shabd)
pub_phir, _ = kunji_beej_se(naya_beej, 0)
print("पुनः प्राप्त पता :", pata_banao(pub_phir))

# किसी ने एक शब्द ग़लत लिखा
galat_shabd = shabd[:]
galat_shabd[5] = "सागर" if shabd[5] != "सागर" else "वन"
pub_galat, _ = kunji_beej_se(beej_banao(galat_shabd), 0)
print("एक शब्द ग़लत    :", pata_banao(pub_galat))
