# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 15 : कार्य का प्रमाण और खनन
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch15.py


# ---------- 15.2 कठिनाई, लक्ष्य और nonce ----------

import hashlib, json

def sha(paath):
    return hashlib.sha256(paath.encode("utf-8")).hexdigest()

def block_hash(block):
    saar = {k: v for k, v in block.items() if k != "hash"}
    return sha(json.dumps(saar, sort_keys=True, ensure_ascii=False))

def khanan(block, kathinai):
    """nonce बदलते जाओ, जब तक हैश 'kathinai' शून्यों से आरम्भ न हो"""
    lakshya = "0" * kathinai
    block["nonce"] = 0
    while True:
        h = block_hash(block)
        if h.startswith(lakshya):
            block["hash"] = h
            return block["nonce"] + 1        # कुल प्रयास
        block["nonce"] += 1

for k in range(1, 6):
    b = {"kram": 1, "pichla_hash": "0" * 64, "lenden": ["रश्मि से अम्मा को 40"]}
    prayas = khanan(b, k)
    print(f"कठिनाई {k} : {prayas:>8,} प्रयास, हैश {b['hash'][:12]}...")


# ---------- 15.3 कॉइनबेस : खनिक का पुरस्कार ----------

def puraskar(unchai):
    """ब्लॉक-ऊँचाई पर पुरस्कार, सातोशी में (1 बिटकॉइन = 10 करोड़ सातोशी)"""
    halving = unchai // 210000
    if halving >= 64:
        return 0
    return (50 * 10**8) >> halving      # >> 1 : आधा (पूर्णाङ्क)

for h in [0, 210000, 420000, 630000, 840000, 1050000]:
    print(f"ऊँचाई {h:>9,} : {puraskar(h) / 10**8} बिटकॉइन")


# ---------- 15.4 छोटी शृङ्खला, असली खनन के साथ ----------

KATHINAI = 4
shrinkhala = []

def naya_block(lenden, khanik):
    pichla = shrinkhala[-1]["hash"] if shrinkhala else "0" * 64
    unchai = len(shrinkhala)
    coinbase = f"कॉइनबेस : {khanik} को {puraskar(unchai)} सातोशी"
    b = {"kram": unchai, "pichla_hash": pichla, "lenden": [coinbase] + lenden}
    prayas = khanan(b, KATHINAI)
    shrinkhala.append(b)
    return prayas

print(naya_block([], "अग्नि"))
print(naya_block(["अग्नि से रश्मि को 1000 सातोशी"], "रश्मि"))
print(naya_block(["रश्मि से अम्मा को 400 सातोशी"], "अग्नि"))

def jaancho(sh):
    for i, b in enumerate(sh):
        if b["hash"] != block_hash(b) or not b["hash"].startswith("0" * KATHINAI):
            return f"ब्लॉक {i} : हैश या कार्य-प्रमाण ग़लत"
        if i > 0 and b["pichla_hash"] != sh[i - 1]["hash"]:
            return f"ब्लॉक {i} : कड़ी टूटी"
    return "शृङ्खला मान्य, हर ब्लॉक पर कार्य का प्रमाण"

print(jaancho(shrinkhala))


# ---------- 15.5 कठिनाई का समायोजन ----------

def samayojan(purani, vastavik_din):
    anupat = 14 / vastavik_din
    anupat = max(0.25, min(4, anupat))     # सीमा : 1/4 से 4 गुना
    return purani * anupat

print(samayojan(100, 10))     # खनिक बढ़े, ब्लॉक जल्दी : कठिनाई बढ़े
print(samayojan(100, 28))     # खनिक घटे, ब्लॉक देर से : कठिनाई घटे
print(samayojan(100, 2))      # बहुत जल्दी : फिर भी अधिकतम 4 गुना
