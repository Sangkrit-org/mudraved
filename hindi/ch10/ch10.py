# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 10 : हैश : आँकड़ों की उँगली-छाप
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch10.py


# ---------- 10.1 हैश फ़ंक्शन क्या है? ----------

import hashlib

def sha(paath):
    """पाठ का SHA-256 हैश, 64 षोडश-आधारी अङ्कों में"""
    return hashlib.sha256(paath.encode("utf-8")).hexdigest()

print(sha("ॐ"))
print(sha("मुद्रावेद"))
print(len(sha("मुद्रावेद")), "अङ्क")


# ---------- 10.2 हैश के पाँच गुण ----------

a = sha("रश्मि ने अम्मा को 40 दिये")
b = sha("रश्मि ने अम्मा को 4 दिये")
print(a)
print(b)

# कितने अङ्क एक ही स्थान पर समान हैं?
saman = sum(1 for x, y in zip(a, b) if x == y)
print("64 में से समान स्थान :", saman)

def bit_antar(h1, h2):
    x = int(h1, 16) ^ int(h2, 16)   # ^ : जहाँ बिट अलग, वहाँ 1
    return bin(x).count("1")

print("256 में से बदले बिट :", bit_antar(a, b))


# ---------- 10.3 एक-तरफ़ा क्यों? ----------

gupt = sha("4821")   # किसी का 4 अङ्कों का PIN, केवल हैश ज्ञात

for pin in range(10000):
    anuman = f"{pin:04d}"
    if sha(anuman) == gupt:
        print("मिल गया :", anuman, "प्रयास :", pin + 1)
        break


# ---------- 10.4 हैश से बही की रक्षा ----------

import json

patrika = [
    ["आरम्भ", "रश्मि", 500],
    ["आरम्भ", "अग्नि", 300],
    ["रश्मि", "अम्मा", 40],
]

def patrika_hash(p):
    # json.dumps : सूची को एक पक्के, निश्चित पाठ में बदलो
    return sha(json.dumps(p, ensure_ascii=False))

muhar = patrika_hash(patrika)
print("मुहर :", muhar[:16], "...")

patrika[2][2] = 4            # कोई चुपके से 40 को 4 कर दे
print("नयी गणना :", patrika_hash(patrika)[:16], "...")
print("बही अछूती?", patrika_hash(patrika) == muhar)


# ---------- 10.5 हैश-पहेली : खनन की झलक ----------

paath = "रश्मि ने अम्मा को 40 दिये"
nonce = 0
while not sha(paath + str(nonce)).startswith("000"):
    nonce = nonce + 1

print("मिला अङ्क (nonce) :", nonce)
print(sha(paath + str(nonce)))
