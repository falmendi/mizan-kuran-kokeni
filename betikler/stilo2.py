# -*- coding: utf-8 -*-
"""KONTROL: Buhari, Kur'an ile AYNI BUYUKLUGE indirgenerek karsilastirilir."""
import pickle, statistics, random
from collections import Counter
random.seed(19)
C=pickle.load(open('corpora2.pkl','rb'))
CH=2500; TOPF=150
allw=[w for a in ['Kuran','Buhari'] for _,_,t in C[a] for w in t.split()]
feats=[w for w,_ in Counter(allw).most_common(TOPF)]

def bloklar_from(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]
def disp(bl):
    prof=[]
    for b in bl:
        c=Counter(b); L=len(b); prof.append([c[f]/L for f in feats])
    k=len(feats)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    d=[sum(abs(z[a][j]-z[b][j]) for j in range(k))/k for a in range(len(z)) for b in range(a+1,len(z))]
    return statistics.mean(d)

q=[w for _,_,t in C['Kuran'] for w in t.split()]
bu=[w for _,_,t in C['Buhari'] for w in t.split()]
nb=len(bloklar_from(q))
print(f"Kur'an: {len(q):,} jeton -> {nb} blok | Buhari: {len(bu):,} jeton")
dq=disp(bloklar_from(q))
print(f"\nKur'an ic dagilim: {dq:.3f}")
# Buhari'den ayni uzunlukta BITISIK dilimler
need=nb*CH
runs=[]
for _ in range(200):
    s=random.randrange(0,len(bu)-need)
    runs.append(disp(bloklar_from(bu[s:s+need])))
m=statistics.mean(runs); sd=statistics.pstdev(runs)
lo=sorted(runs)[int(.025*len(runs))]; hi=sorted(runs)[int(.975*len(runs))]
print(f"Buhari, ayni buyuklukte bitisik dilim (200 tekrar):")
print(f"   ortalama {m:.3f}  sd {sd:.3f}  %95 aralik [{lo:.3f}, {hi:.3f}]")
print(f"   Kur'an bu dagilimin altinda mi: {'EVET' if dq<lo else 'HAYIR'}  (z = {(dq-m)/sd:+.2f})")
p=(sum(1 for r in runs if r<=dq)+1)/(len(runs)+1)
print(f"   p = {p:.4f}")
# Ek: Kur'an'in kendi icinde Mekki/Medeni ayrimi dagilimi acikliyor mu?
print("\n--- Kur'an ici: uzun/kisa ayet bloklari (kronoloji vekili) ---")
vs=[(len(t.split()),t) for _,_,t in C['Kuran']]
avg=sum(x for x,_ in vs)/len(vs)
kisa=[w for L,t in vs if L<=avg for w in t.split()]
uzun=[w for L,t in vs if L>avg for w in t.split()]
for ad,ws in [('kisa ayetler (erken vekili)',kisa),('uzun ayetler (gec vekili)',uzun)]:
    bl=bloklar_from(ws)
    if len(bl)>=4: print(f"   {ad:<32} {len(bl):>3} blok  Delta={disp(bl):.3f}")
