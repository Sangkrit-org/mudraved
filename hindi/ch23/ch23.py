# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# मुद्रावेद : कौड़ी से बिटकॉइन तक : अध्याय 23 : भारत में क़ानून, कर और डिजिटल रुपया
# https://github.com/Sangkrit-org/mudraved
#
# पुस्तक के सारे कोड-खण्ड, उसी क्रम में। ऊपर से नीचे तक एक साथ चलाओ:  python ch23.py


# ---------- 23.5 एक सरलीकृत कर-गणना ----------

def vda_kar(saude, upkar=0.04):
    """saude : (नाम, ख़रीद-लागत, बिक्री-मूल्य) की सूची। सरलीकृत!"""
    kul_kar = 0
    for naam, kharid, bikri in saude:
        labh = bikri - kharid
        tds = 0.01 * bikri                       # बिक्री पर 1% TDS (सरलीकृत)
        if labh > 0:
            kar = 0.30 * labh * (1 + upkar)      # 30% + उपकर
        else:
            kar = 0                              # हानि : कर नहीं, पर कोई समायोजन भी नहीं
        kul_kar += kar
        print(f"{naam:<6} लाभ/हानि {labh:>9,}  कर {kar:>9,.0f}  TDS कटा {tds:>6,.0f}")
    return kul_kar

saude = [("सिक्का-क", 100000, 150000),     # 50,000 लाभ
         ("सिक्का-ख", 80000, 60000)]       # 20,000 हानि
kar = vda_kar(saude)
print(f"कुल कर : {kar:,.0f}")
print("कुल शुद्ध लाभ :", 50000 - 20000, " पर कर लगा 50,000 के लाभ पर")
