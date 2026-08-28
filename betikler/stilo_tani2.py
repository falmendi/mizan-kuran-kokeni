# -*- coding: utf-8 -*-
"""Mekanizma: ozellik kumesi kirlenmesi."""
import re, statistics
from collections import Counter
TOPF=150
AR_DIAC=re.compile(r'[ً-ْٰـٓ-ٟۖ-ۭ]')
def norm(s):
    s=AR_DIAC.sub('',s or '').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي')
    return re.sub(r'\s+',' ',re.sub(r'[^ء-ي\s]',' ',s)).strip()
def tanzil(y):
    ws=[]
    for s in open(y,encoding="utf-8"):
        p=s.rstrip("\n").split("|")
        if len(p)>=3 and p[0].isdigit(): ws+=norm(p[2]).split()
    return ws
Q=tanzil("tz-uthmani.txt")
TAM=[w for s in open("bukhari_tam.txt",encoding="utf-8") for w in s.split()]
MAT=[w for s in open("bukhari_matn.txt",encoding="utf-8") for w in s.split()]
cq=Counter(Q); nq=len(Q)

for ad, B in [("tam metin", TAM), ("yalniz matn", MAT)]:
    feats=[w for w,_ in Counter(Q+B).most_common(TOPF)]
    yok=[f for f in feats if cq[f]==0]
    nadir=[f for f in feats if 0<cq[f]/nq*1000<0.1]
    kapsam=sum(cq[f] for f in feats)/nq
    print(f"\n=== ozellik kumesi: Kur'an + Buhari({ad}) ===")
    print(f"  Kur'an'da HIC gecmeyen ozellik : {len(yok)} / {TOPF}")
    print(f"  Kur'an'da binde 0.1'den seyrek : {len(nadir)} / {TOPF}")
    print(f"  ozelliklerin Kur'an metnini kaplama orani: %{kapsam*100:.1f}")
    if yok: print("  ornekler:", " · ".join(yok[:8]))
