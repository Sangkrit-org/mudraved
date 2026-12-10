# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 21 : अस्थिरता, सट्टा और बुलबुले
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch21.py


# ---------- 21.2 अस्थिरता का गणित ----------

print("गिरावट   वापसी के लिए आवश्यक चढ़ाव")
for girawat in [10, 25, 50, 75, 90, 99]:
    bacha = 1 - girawat / 100
    chadhav = (1 / bacha - 1) * 100
    print(f"{girawat:>5}%   {chadhav:>10,.0f}%")

mulya = 100
for din in range(100):
    mulya = mulya * 1.10      # एक दिन 10% ऊपर
    mulya = mulya * 0.90      # अगले दिन 10% नीचे
print(f"200 दिन बाद : {mulya:.2f}")


# ---------- 21.3 उधार पर सट्टा : एक झटके में समाप्त ----------

def liquidation(guna):
    """कितने प्रतिशत गिरावट पर पूरी पूँजी समाप्त (शुल्क और ब्याज छोड़ कर)"""
    return 100 / guna

for g in [2, 5, 10, 20, 50, 100]:
    print(f"{g:>3} गुना लीवरेज : {liquidation(g):>5.1f}% गिरावट पर सब समाप्त")
