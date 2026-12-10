# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 17 : लेन-देन और UTXO
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch17.py


# ---------- 17.3 Python में UTXO-बही ----------

import hashlib, json

def sha(paath):
    return hashlib.sha256(paath.encode("utf-8")).hexdigest()

def kunji_yugal(p, q, e=65537):
    return (e, p * q), (pow(e, -1, (p - 1) * (q - 1)), p * q)

def hastakshar(sandesh, niji):
    d, n = niji
    return pow(int(sha(sandesh), 16) % n, d, n)

def jaancho_hs(sandesh, s, pub):
    e, n = pub
    return pow(s, e, n) == int(sha(sandesh), 16) % n

rashmi = kunji_yugal(104729, 1299709)
amma = kunji_yugal(15485863, 32452843)
rohan = kunji_yugal(179424673, 373587883)
print("तीन कुञ्जी-युगल तैयार")

utxo = {}     # (txid, क्रमाङ्क) -> {"rashi": ..., "tala": सार्वजनिक कुञ्जी}

def vivaran(tx):
    return json.dumps({"inputs": tx["inputs"], "outputs": tx["outputs"]}, sort_keys=True)

def txid(tx):
    return sha(vivaran(tx))[:16]          # छोटा करके, पढ़ने में सरल

# उत्पत्ति : रश्मि को 50,000 सातोशी का एक "कॉइनबेस" नोट
arambh = {"inputs": [], "outputs": [[50000, list(rashmi[0])]]}
t0 = txid(arambh)
utxo[(t0, 0)] = {"rashi": 50000, "tala": rashmi[0]}
print("आरम्भिक UTXO :", (t0, 0), utxo[(t0, 0)]["rashi"])

def tx_banao(inputs, outputs, niji_kunjiyan):
    tx = {"inputs": [list(i) for i in inputs], "outputs": outputs}
    v = vivaran(tx)
    tx["hastakshar"] = [hastakshar(v, k) for k in niji_kunjiyan]
    return tx

def tx_lagao(tx):
    v = vivaran(tx)
    andar = 0
    for i, inp in enumerate(tx["inputs"]):
        kunji = tuple(inp)
        if kunji not in utxo:                                   # नियम 1
            return "अस्वीकृत : UTXO नहीं मिला (पहले ही खर्च, या है ही नहीं)"
        if not jaancho_hs(v, tx["hastakshar"][i], utxo[kunji]["tala"]):   # नियम 2
            return "अस्वीकृत : हस्ताक्षर ताले से मेल नहीं खाता"
        andar += utxo[kunji]["rashi"]
    bahar = sum(r for r, _ in tx["outputs"])
    if any(r <= 0 for r, _ in tx["outputs"]):                   # नियम 3
        return "अस्वीकृत : शून्य या ऋणात्मक आउटपुट"
    if bahar > andar:                                           # नियम 4
        return "अस्वीकृत : आउटपुट इनपुट से अधिक"
    if len(set(map(tuple, tx["inputs"]))) != len(tx["inputs"]):  # नियम 5
        return "अस्वीकृत : एक ही UTXO दो बार"
    for inp in tx["inputs"]:
        del utxo[tuple(inp)]                                    # पुराने नोट नष्ट
    t = txid(tx)
    for k, (r, tala) in enumerate(tx["outputs"]):
        utxo[(t, k)] = {"rashi": r, "tala": tuple(tala)}        # नये नोट
    return f"स्वीकृत, txid {t}, शुल्क {andar - bahar}"


# ---------- 17.4 चलाकर देखो ----------

tx1 = tx_banao([(t0, 0)],
               [[12000, list(amma[0])], [37500, list(rashmi[0])]],
               [rashmi[1]])
print(tx_lagao(tx1))

def shesh(pub):
    return sum(u["rashi"] for u in utxo.values() if u["tala"] == pub)

print("रश्मि :", shesh(rashmi[0]), " अम्मा :", shesh(amma[0]))

# 1. रश्मि वही पुराना नोट दोबारा रोहण को दे (दोहरा खर्च)
tx2 = tx_banao([(t0, 0)], [[50000, list(rohan[0])]], [rashmi[1]])
print("दोहरा खर्च :", tx_lagao(tx2))

# 2. रोहण, अम्मा का नोट अपनी कुञ्जी से खर्च करे
t1 = txid(tx1)
tx3 = tx_banao([(t1, 0)], [[12000, list(rohan[0])]], [rohan[1]])
print("चोरी :", tx_lagao(tx3))

# 3. अम्मा 12,000 के नोट से 15,000 भेजे
tx4 = tx_banao([(t1, 0)], [[15000, list(rohan[0])]], [amma[1]])
print("अधिक खर्च :", tx_lagao(tx4))

# और एक सच्चा लेन-देन : अम्मा रोहण को 5,000, छुट्टा 6,800, शुल्क 200
tx5 = tx_banao([(t1, 0)], [[5000, list(rohan[0])], [6800, list(amma[0])]], [amma[1]])
print("सच्चा :", tx_lagao(tx5))
print("UTXO की सङ्ख्या :", len(utxo))
