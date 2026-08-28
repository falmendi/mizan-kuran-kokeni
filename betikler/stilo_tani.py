# -*- coding: utf-8 -*-
"""I-80 tanisi: %27 -> %7 dususu nereden geliyor?"""
import re, statistics, random, csv, glob
from collections import Counter
random.seed(19)
csv.field_size_limit(10**7)
CH=2500; TOPF=150
AR_DIAC=re.compile(r'[ً-ْٰـٓ-ٟۖ-ۭ]')
def norm(s):
    s=AR_DIAC.sub('',s or '').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي')
    return re.sub(r'\s+',' ',re.sub(r'[^ء-ي\s]',' ',s)).strip()

isnad=[]
for f in sorted(glob.glob("Bukhari/Chapter*.csv"), key=lambda x:int(re.search(r'(\d+)',x.split('/')[-1]).group(1))):
    with open(f,encoding="utf-8-sig",newline="") as fh:
        for row in csv.DictReader(fh):
            s=norm(row.get("Arabic_Isnad",""))
            if s: isnad.append(s)
IS=[w for x in isnad for w in x.split()]
TAM=[w for sat in open("bukhari_tam.txt",encoding="utf-8") for w in sat.split()]
MAT=[w for sat in open("bukhari_matn.txt",encoding="utf-8") for w in sat.split()]
print(f"tam metin  : {len(TAM):,} jeton")
print(f"isnad      : {len(IS):,} jeton  (%{100*len(IS)/len(TAM):.0f})")
print(f"matn       : {len(MAT):,} jeton  (%{100*len(MAT)/len(TAM):.0f})")

def bl(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]
def dag(b,f):
    prof=[]
    for x in b:
        c=Counter(x); L=len(x); prof.append([c[k]/L for k in f])
    k=len(f)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    return statistics.mean([sum(abs(z[a][j]-z[b2][j]) for j in range(k))/k
            for a in range(len(z)) for b2 in range(a+1,len(z))])

print("\n### isnad tek basina ne kadar dagilimli (kendi ozellik kumesinde)")
for ad,ws in [("isnad",IS),("matn",MAT),("tam",TAM)]:
    f=[w for w,_ in Counter(ws).most_common(TOPF)]
    print(f"  {ad:<6} {dag(bl(ws),f):.3f}   ({len(bl(ws))} blok)")

print("\n### DENETIM: ayni korpusun iki yarisi (olcut saglamligi)")
yar=len(MAT)//2
f=[w for w,_ in Counter(MAT).most_common(TOPF)]
print(f"  matn ilk yari  : {dag(bl(MAT[:yar]),f):.3f}")
print(f"  matn ikinci yari: {dag(bl(MAT[yar:]),f):.3f}")
