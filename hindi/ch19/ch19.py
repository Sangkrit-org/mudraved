# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 19 : पूरा छोटा ब्लॉकचेन
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch19.py


# ---------- 19.1 टुकड़ों का सङ्ग्रह ----------

import hashlib, json, copy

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

KATHINAI = 3
PURASKAR = 5000

def vivaran(tx):
    # कॉइनबेस में "unchai" भी, ताकि हर कॉइनबेस का txid अलग हो
    return json.dumps({"inputs": tx["inputs"], "outputs": tx["outputs"],
                       "unchai": tx.get("unchai")}, sort_keys=True)

def txid(tx):
    return sha(vivaran(tx))[:16]

def tx_banao(inputs, outputs, niji_kunjiyan):
    tx = {"inputs": [list(i) for i in inputs], "outputs": outputs}
    tx["hastakshar"] = [hastakshar(vivaran(tx), k) for k in niji_kunjiyan]
    return tx

def block_hash(b):
    saar = {k: v for k, v in b.items() if k != "hash"}
    return sha(json.dumps(saar, sort_keys=True))

def tx_jaancho(tx, utxo):
    """लेन-देन मान्य हो तो शुल्क लौटाओ, वरना None"""
    v = vivaran(tx); andar = 0; dekhe = set()
    for i, inp in enumerate(tx["inputs"]):
        k = tuple(inp)
        if k in dekhe or k not in utxo:
            return None
        if not jaancho_hs(v, tx["hastakshar"][i], tuple(utxo[k]["tala"])):
            return None
        dekhe.add(k); andar += utxo[k]["rashi"]
    bahar = sum(r for r, _ in tx["outputs"])
    if any(r <= 0 for r, _ in tx["outputs"]) or bahar > andar:
        return None
    return andar - bahar

def tx_lagao(tx, utxo):
    for inp in tx["inputs"]:
        del utxo[tuple(inp)]
    t = txid(tx)
    for k, (r, tala) in enumerate(tx["outputs"]):
        utxo[(t, k)] = {"rashi": r, "tala": tala}


# ---------- 19.2 पूरी शृङ्खला की जाँच ----------

def shrinkhala_jaancho(sh):
    """पूरी शृङ्खला उत्पत्ति से दोहराओ; मान्य हो तो UTXO-समूह, वरना None"""
    utxo = {}
    for i, b in enumerate(sh):
        if b["hash"] != block_hash(b) or not b["hash"].startswith("0" * KATHINAI):
            return None
        pichla = sh[i - 1]["hash"] if i > 0 else "0" * 64
        if b["pichla_hash"] != pichla:
            return None
        cb, baaki = b["lenden"][0], b["lenden"][1:]
        if cb["inputs"] != [] or cb.get("unchai") != i:
            return None
        shulk = 0
        for tx in baaki:
            f = tx_jaancho(tx, utxo)
            if f is None:
                return None
            shulk += f
            tx_lagao(tx, utxo)
        if sum(r for r, _ in cb["outputs"]) > PURASKAR + shulk:
            return None
        tx_lagao(cb, utxo)
    return utxo


# ---------- 19.3 नोड ----------

class Node:
    def __init__(self, naam):
        self.naam = naam
        self.shrinkhala = []
        self.mempool = []

    def utxo(self):
        return shrinkhala_jaancho(self.shrinkhala)

    def lenden_lo(self, tx):
        if tx_jaancho(tx, self.utxo()) is not None:
            self.mempool.append(tx)
            return "प्रतीक्षा-सूची में"
        return "अस्वीकृत"

    def khanan(self, khanik_pub):
        utxo = self.utxo(); chune = []; shulk = 0
        for tx in self.mempool:
            f = tx_jaancho(tx, utxo)
            if f is not None:
                tx_lagao(tx, utxo); chune.append(tx); shulk += f
        unchai = len(self.shrinkhala)
        cb = {"inputs": [], "outputs": [[PURASKAR + shulk, list(khanik_pub)]],
              "unchai": unchai, "hastakshar": []}
        b = {"pichla_hash": self.shrinkhala[-1]["hash"] if self.shrinkhala else "0" * 64,
             "lenden": [cb] + chune, "nonce": 0}
        while not block_hash(b).startswith("0" * KATHINAI):
            b["nonce"] += 1
        b["hash"] = block_hash(b)
        self.shrinkhala.append(b)
        self.mempool = [t for t in self.mempool if t not in chune]
        return b

    def shrinkhala_lo(self, doosri):
        if shrinkhala_jaancho(doosri) is None:
            return "अमान्य शृङ्खला, अस्वीकार"
        if len(doosri) * 16**KATHINAI > len(self.shrinkhala) * 16**KATHINAI:
            self.shrinkhala = copy.deepcopy(doosri)
            return "अधिक कार्य वाली शृङ्खला, अपनायी"
        return "मेरी शृङ्खला बराबर या भारी, अपनी रखी"


# ---------- 19.4 नेटवर्क चलाओ ----------

def shesh(node, pub):
    return sum(u["rashi"] for u in node.utxo().values() if tuple(u["tala"]) == tuple(pub))

rashmi = kunji_yugal(104729, 1299709)
amma = kunji_yugal(15485863, 32452843)
rohan = kunji_yugal(179424673, 373587883)
A, B, C = Node("रश्मि का नोड"), Node("रोहण का नोड"), Node("अम्मा का नोड")
print("तीन नोड तैयार :", A.naam, "|", B.naam, "|", C.naam)

b0 = A.khanan(rashmi[0])
for n in (B, C):
    print(n.naam, ":", n.shrinkhala_lo(A.shrinkhala))
print("रश्मि का शेष :", shesh(C, rashmi[0]))

t0 = txid(b0["lenden"][0])
tx = tx_banao([(t0, 0)], [[2000, list(amma[0])], [2900, list(rashmi[0])]], [rashmi[1]])
for n in (A, B, C):
    print(n.naam, ":", n.lenden_lo(tx))
B.khanan(rohan[0])
for n in (A, C):
    print(n.naam, ":", n.shrinkhala_lo(B.shrinkhala))
for naam, k in [("रश्मि", rashmi), ("अम्मा", amma), ("रोहण", rohan)]:
    print(naam, ":", shesh(C, k[0]))


# ---------- 19.5 धोखा : पुरानी शृङ्खला से नयी शाखा ----------

# पुरानी शृङ्खला से धोखा
gupt = Node("रश्मि का गुप्त नोड")
gupt.shrinkhala = copy.deepcopy(A.shrinkhala[:1])
dusra = kunji_yugal(512927357, 694847539)    # रश्मि का दूसरा पता
dhokha = tx_banao([(t0, 0)], [[4900, list(dusra[0])]], [rashmi[1]])
print("गुप्त नोड :", gupt.lenden_lo(dhokha))
gupt.khanan(rashmi[0]); gupt.khanan(rashmi[0])
print("गुप्त शृङ्खला की लम्बाई :", len(gupt.shrinkhala), " सार्वजनिक :", len(C.shrinkhala))
print(C.naam, ":", C.shrinkhala_lo(gupt.shrinkhala))
print("अम्मा का शेष अब :", shesh(C, amma[0]))
print("रश्मि के दूसरे पते पर :", shesh(C, dusra[0]))
