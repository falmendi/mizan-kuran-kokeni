# -*- coding: utf-8 -*-
"""KIRAAT BOSLUGUNUN YERINE: bozunum stres testi.
Soru: Aile A ve B sonuclarini degistirmek icin metinde KAC jetonun degismesi gerekir?
Warsh'a erismeden, TUM kiraat farklarini birden kapsayan bir duyarlilik olcumu."""
import pickle, random, json
from collections import Counter
from math import comb
C=pickle.load(open('corpora.pkl','rb'))
base=[w for _,_,t in C['Kuran'] for w in t.split()]
N=len(base); vocab=list(set(base))
S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
def fam(words, rng):
    freq=Counter(words); top=freq.most_common(TOPN); cs=Counter(c for _,c in top)
    lo,hi=min(cs),max(cs); Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin)
    null=[]
    for _ in range(3000):
        t=0
        for s in Sin:
            w=max(1,int(s*0.2)); cand=[x for x in range(max(lo,s-w),min(hi,s+w)+1) if x!=s]
            t+=cs[rng.choice(cand)] if cand else 0
        null.append(t)
    m=sum(null)/len(null); p=(sum(1 for x in null if x>=obs)+1)/3001
    byc=Counter(c for _,c in top); pairs=sum(comb(n,2) for n in byc.values() if n>=2)
    hp=sum(n for n in byc.values() if n>=2)
    return obs,m,p,pairs,100*hp/500
print(f"Kur'an tabani: {N:,} jeton")
print(f"{'bozunum':<28}{'% metin':>9}{'A gözl.':>9}{'A boş':>8}{'A p':>8}{'B çift':>9}{'B %':>7}")
for k in [0, 500, 1000, 2000, 5000, 10000, 20000]:
    reps=1 if k==0 else 5
    res=[]
    for r in range(reps):
        rng=random.Random(19+r); ws=list(base)
        idx=rng.sample(range(N), k) if k else []
        for i in idx: ws[i]=rng.choice(vocab)
        res.append(fam(ws, rng))
    obs=sum(x[0] for x in res)/reps; m=sum(x[1] for x in res)/reps
    p=sum(x[2] for x in res)/reps; pr=sum(x[3] for x in res)/reps; pc=sum(x[4] for x in res)/reps
    lab=f"{k:,} jeton" + (" (temel)" if k==0 else f" x{reps}")
    print(f"{lab:<28}{100*k/N:>8.1f}%{obs:>9.1f}{m:>8.1f}{p:>8.3f}{pr:>9,.0f}{pc:>6.1f}%")
