# -*- coding: utf-8 -*-
"""EKSIKLERI KAPATMA: (1) Arapca kontrol = Buhari  (2) surum testi = SBLGNT
   (3) Tanah artigi tanisi. Ayni on-kayit, ayni parametreler."""
import json, re, glob, pickle, random, unicodedata
from collections import Counter
from math import comb
random.seed(19)
import parse as P

# ---- Buhari (Arapca kontrol) ----
d = json.load(open('bukhari.json'))
buh = [(1, i, P.norm_ar(h['text'])) for i, h in enumerate(d['hadiths'])]

# ---- SBLGNT (surum kontrolu) ----
sbl = []
for f in sorted(glob.glob('sblgnt/*.txt')):
    bk = f.split('/')[-1][:2]
    cur, buf = None, []
    for line in open(f, encoding='utf-8'):
        p = line.split()
        if len(p) < 5: continue
        bcv, w = p[0], P.norm_gr(p[4])
        if bcv != cur:
            if cur: sbl.append((bk, cur, ' '.join(buf)))
            cur, buf = bcv, []
        if w: buf.append(w)
    if cur: sbl.append((bk, cur, ' '.join(buf)))

C = pickle.load(open('corpora.pkl','rb'))
C['Buhari'] = buh; C['YA_SBLGNT'] = sbl
pickle.dump(C, open('corpora2.pkl','wb'))
for k in ['Buhari','YA_SBLGNT']:
    v=C[k]; print(f"{k:<10} birim={len(v):>6} kelime={sum(len(t.split()) for _,_,t in v):>7} harf={sum(len(t.replace(' ','')) for _,_,t in v):>8}")

S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
print("\n=== AILE A (buyukluk-eslestirilmis bos model) ===")
for name in ['Kuran','Buhari','YeniAhit','YA_SBLGNT']:
    freq=Counter(w for _,_,t in C[name] for w in t.split()); top=freq.most_common(TOPN)
    cs=Counter(c for _,c in top); lo,hi=min(cs),max(cs)
    Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin)
    null=[]
    for _ in range(20000):
        tot=0
        for s in Sin:
            w=max(1,int(s*0.2)); cand=[x for x in range(max(lo,s-w),min(hi,s+w)+1) if x!=s]
            tot+=cs[random.choice(cand)] if cand else 0
        null.append(tot)
    m=sum(null)/len(null); p=(sum(1 for x in null if x>=obs)+1)/20001
    print(f"  {name:<10} gozlenen={obs:>3}  bos={m:>6.2f}  p={p:.4f}")

print("\n=== AILE B (esit frekansli ciftler) ===")
for name in ['Kuran','Buhari','Tanah','YeniAhit','YA_SBLGNT']:
    freq=Counter(w for _,_,t in C[name] for w in t.split()); top=freq.most_common(TOPN)
    byc=Counter(c for _,c in top); pairs=sum(comb(n,2) for n in byc.values() if n>=2)
    hp=sum(n for n in byc.values() if n>=2)
    print(f"  {name:<10} cift={pairs:>6,}  esi olan={hp:>3}/500  (%{100*hp/500:.1f})")
