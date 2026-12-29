# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 14 : ब्लॉक और शृङ्खला
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch14.py


# ---------- 14.2 Python में ब्लॉक ----------

import hashlib, json

def sha(paath):
    return hashlib.sha256(paath.encode("utf-8")).hexdigest()

def block_banao(kram, pichla_hash, lenden):
    block = {
        "kram": kram,                 # ब्लॉक सङ्ख्या (ऊँचाई)
        "pichla_hash": pichla_hash,   # पिछले ब्लॉक का हैश
        "lenden": lenden,             # लेन-देनों की सूची
    }
    block["hash"] = block_hash(block)
    return block

def block_hash(block):
    # "hash" को छोड़ कर बाक़ी सब का हैश
    saar = {k: v for k, v in block.items() if k != "hash"}
    return sha(json.dumps(saar, sort_keys=True, ensure_ascii=False))

utpatti = block_banao(0, "0" * 64, ["आरम्भ : रश्मि को 500", "आरम्भ : अग्नि को 300"])
print("ब्लॉक 0 का हैश :", utpatti["hash"][:20], "...")


# ---------- 14.3 शृङ्खला बनाना ----------

shrinkhala = [utpatti]

def jodo(lenden):
    pichla = shrinkhala[-1]
    naya = block_banao(pichla["kram"] + 1, pichla["hash"], lenden)
    shrinkhala.append(naya)

jodo(["रश्मि से अम्मा को 40"])
jodo(["अग्नि से रश्मि को 100", "अम्मा से अग्नि को 15"])
jodo(["रश्मि से अग्नि को 60"])

for b in shrinkhala:
    print(b["kram"], "पिछला :", b["pichla_hash"][:8], " अपना :", b["hash"][:8])


# ---------- 14.4 शृङ्खला की जाँच ----------

def shrinkhala_jaancho(sh):
    for i, b in enumerate(sh):
        if b["hash"] != block_hash(b):
            return f"ब्लॉक {i} : सामग्री बदली गयी है"
        if i > 0 and b["pichla_hash"] != sh[i - 1]["hash"]:
            return f"ब्लॉक {i} : कड़ी टूटी है"
    return "शृङ्खला मान्य"

print(shrinkhala_jaancho(shrinkhala))


# ---------- 14.5 पुराना पन्ना बदलने की कोशिश ----------

import copy
nakli = copy.deepcopy(shrinkhala)
nakli[1]["lenden"][0] = "रश्मि से अम्मा को 4"
print("कोशिश 1 :", shrinkhala_jaancho(nakli))

# चालाक धोखेबाज़ : ब्लॉक 1 का हैश भी फिर से गिन दे
nakli[1]["hash"] = block_hash(nakli[1])
print("कोशिश 2 :", shrinkhala_jaancho(nakli))

# बहुत चालाक धोखेबाज़ : आगे के सारे ब्लॉक भी फिर से बना दे
for i in range(1, len(nakli)):
    nakli[i]["pichla_hash"] = nakli[i - 1]["hash"]
    nakli[i]["hash"] = block_hash(nakli[i])
print("कोशिश 3 :", shrinkhala_jaancho(nakli))
print("पर अन्तिम हैश मूल से मेल? ", nakli[-1]["hash"] == shrinkhala[-1]["hash"])


# ---------- 14.6 मर्कल वृक्ष : हज़ारों का एक हैश ----------

def merkle_mool(lenden):
    star = [sha(l) for l in lenden]          # पत्तियाँ
    while len(star) > 1:
        if len(star) % 2 == 1:
            star.append(star[-1])            # विषम हो तो अन्तिम दोहराओ
        star = [sha(star[i] + star[i + 1]) for i in range(0, len(star), 2)]
    return star[0]

ld = ["क से ख को 10", "ख से ग को 5", "ग से घ को 2", "घ से क को 1"]
print("मर्कल मूल :", merkle_mool(ld)[:20], "...")
ld[2] = "ग से घ को 20"
print("एक बदला  :", merkle_mool(ld)[:20], "...")
