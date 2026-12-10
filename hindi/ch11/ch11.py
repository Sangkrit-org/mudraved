# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 11 : सार्वजनिक और निजी कुञ्जी
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch11.py


# ---------- 11.2 घड़ी वाला गणित ----------

print((10 + 5) % 12)        # घड़ी : 3 बजे
print(17 % 5)               # 17 को 5 से भाग, शेष 2
print(pow(7, 2, 10))        # 7² = 49, शेष 9
print(pow(3, 200, 1000))    # 3²⁰⁰ के अन्तिम तीन अङ्क : 001


# ---------- 11.4 आर्यभट का कुट्टक : "प्रतिलोम" निकालना ----------

def kuttak(a, b):
    """विस्तारित यूक्लिड (कुट्टक) : g = gcd(a,b), और x, y जिससे a*x + b*y = g"""
    if b == 0:
        return a, 1, 0
    g, x, y = kuttak(b, a % b)
    return g, y, x - (a // b) * y

def pratilom(e, m):
    g, x, _ = kuttak(e, m)
    if g != 1:
        raise ValueError("प्रतिलोम नहीं है")
    return x % m

print(kuttak(17, 3120))
print("17 का प्रतिलोम (mod 3120) :", pratilom(17, 3120))
print("जाँच :", (17 * pratilom(17, 3120)) % 3120)
print("Python के pow से :", pow(17, -1, 3120))


# ---------- 11.5 खिलौना-RSA : अपना कुञ्जी-युगल ----------

def kunji_yugal(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pratilom(e, phi)
    return (e, n), (d, n)

sarvajanik, niji = kunji_yugal(61, 53, 17)
print("सार्वजनिक कुञ्जी :", sarvajanik)
print("निजी कुञ्जी     :", niji)

def band_karo(m, kunji):
    e, n = kunji
    return pow(m, e, n)

def kholo(c, kunji):
    d, n = kunji
    return pow(c, d, n)

sandesh = 1935                      # RBI की स्थापना का वर्ष
tala = band_karo(sandesh, sarvajanik)
print("बन्द सन्देश :", tala)
print("खोला गया   :", kholo(tala, niji))
