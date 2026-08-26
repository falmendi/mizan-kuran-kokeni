# -*- coding: utf-8 -*-
"""04-B · STILOMETRI: ic homojenlik olcumu.
ON-KAYIT (sonuc gorulmeden sabitlendi):
 - Birim: 2500 jetonluk ardisik bloklar (Eder 2015 esigi)
 - Ozellik: birlesik korpusun en sik 150 jetonu, bagil frekans
 - Metrik: Burrows's Delta (z-skor uzerinden ortalama mutlak fark)
 - Olcut: korpus ICI ortalama ikili Delta = uslup dagilimi. Dusuk = homojen.
 - Ana karsilastirma: Kur'an vs Buhari (AYNI DIL, biri bilinen derleme).
 - Capraz dil karsilastirmasi yapilmaz; her dil kendi icinde degerlendirilir.
"""
import pickle, statistics
from collections import Counter
C=pickle.load(open('corpora2.pkl','rb'))
CH=2500; TOPF=150

def bloklar(verses, n=CH):
    ws=[w for _,_,t in verses for w in t.split()]
    return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]

def delta_ici(gruplar, feats):
    # her blok icin bagil frekans
    prof=[]
    for b in gruplar:
        c=Counter(b); L=len(b)
        prof.append([c[f]/L for f in feats])
    # ozellik bazinda z-skor (tum bloklar uzerinden)
    k=len(feats); mu=[]; sd=[]
    for j in range(k):
        col=[p[j] for p in prof]; m=statistics.mean(col)
        s=statistics.pstdev(col) or 1e-12; mu.append(m); sd.append(s)
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    d=[]
    for a in range(len(z)):
        for b in range(a+1,len(z)):
            d.append(sum(abs(z[a][j]-z[b][j]) for j in range(k))/k)
    return d, z

print(f"{'korpus':<26}{'blok':>6}{'ort. Delta':>12}{'medyan':>9}{'std':>8}")
sonuc={}
GRUP={'Arapca':['Kuran','Buhari'],'Ibranice':['Tanah'],'Yunanca':['YeniAhit']}
for dil, adlar in GRUP.items():
    # ozellik listesi: o dildeki tum korpuslarin birlesimi
    allw=[w for a in adlar for _,_,t in C[a] for w in t.split()]
    feats=[w for w,_ in Counter(allw).most_common(TOPF)]
    for a in adlar:
        bl=bloklar(C[a])
        if len(bl)<4: print(f"  {a}: yetersiz blok"); continue
        d,_=delta_ici(bl,feats)
        sonuc[a]=(len(bl),statistics.mean(d),statistics.median(d),statistics.pstdev(d))
        print(f"{a+' ('+dil+')':<26}{len(bl):>6}{statistics.mean(d):>12.3f}{statistics.median(d):>9.3f}{statistics.pstdev(d):>8.3f}")

print("\n--- ANA KARSILASTIRMA: ayni dil, ayni ozellik kumesi ---")
k,b = sonuc['Kuran'][1], sonuc['Buhari'][1]
print(f"  Kur'an ic dagilim : {k:.3f}")
print(f"  Buhari ic dagilim : {b:.3f}   (bilinen derleme, cok raviden)")
print(f"  oran: {k/b:.2f}  ->  Kur'an {'DAHA HOMOJEN' if k<b else 'DAHA HETEROJEN'}")
