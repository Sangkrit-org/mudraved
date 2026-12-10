# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 16 : सर्वसम्मति और नेटवर्क
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch16.py


# ---------- 16.2 सब से अधिक कार्य वाली शृङ्खला ----------

def kul_karya(shakha):
    # हर ब्लॉक का कार्य = 16 ** (कठिनाई); यहाँ हर ब्लॉक की कठिनाई सूची में दी है
    return sum(16 ** k for k in shakha)

shakha_ka = [4, 4, 4]          # तीन ब्लॉक, हर एक कठिनाई 4
shakha_kha = [4, 4, 4, 4]      # चार ब्लॉक
shakha_ga = [4, 4, 5]          # तीन ब्लॉक, पर अन्तिम अधिक कठिन

for naam, s in [("क", shakha_ka), ("ख", shakha_kha), ("ग", shakha_ga)]:
    print(naam, len(s), "ब्लॉक, कुल कार्य", f"{kul_karya(s):,}")

sab = {"क": shakha_ka, "ख": shakha_kha, "ग": shakha_ga}
print("मान्य शाखा :", max(sab, key=lambda n: kul_karya(sab[n])))


# ---------- 16.4 51% आक्रमण : श्वेत-पत्र का गणित ----------

from math import exp, factorial

def safalta(q, z):
    """धोखेबाज़ के पास शक्ति q, दुकानदार z पुष्टियाँ रुके : सफलता की सम्भावना"""
    p = 1 - q
    if q >= p:
        return 1.0
    lam = z * q / p
    s = 1.0
    for k in range(z + 1):
        poisson = exp(-lam) * lam**k / factorial(k)
        s -= poisson * (1 - (q / p) ** (z - k))
    return s

for q in [0.10, 0.30, 0.45]:
    pankti = "  ".join(f"z={z}: {safalta(q, z):.6f}" for z in [0, 2, 6, 10])
    print(f"q={q:.2f} | {pankti}")
