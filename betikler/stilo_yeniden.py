# -*- coding: utf-8 -*-
"""I-80 · 04-B stilometri testinin KUNYELI korpuslarla yeniden uretimi (K-121).

ONCEKI: Kur'an = t_quran.json (kunye var), Buhari = "acik hadis korpuslari" (KUNYE YOK).
SIMDI  : Kur'an = Tanzil.net Uthmani + Simple (CC BY 3.0)
         Buhari = LK-Hadith-Corpus, Leeds Univ. + King Saud Univ.
                  (Altammami, Atwell & Alsalka 2019), Bukhari klasoru "gold standard",
                  97 bab, 7.345 hadis. Isnad ve matn AYRI sutunlarda.

Yontem 04c'deki `stilo.py` ve `stilo2.py`den DEGISTIRILMEDEN alindi:
  birim 2500 jeton · ozellik en sik 150 jeton · Burrows's Delta · korpus ICI ortalama.
"""
import re, statistics, random, json
from collections import Counter
random.seed(19)
CH=2500; TOPF=150

AR_DIAC = re.compile(r'[ً-ْٰـٓ-ٟۖ-ۭ]')
def norm_ar(s):
    s = AR_DIAC.sub('', s or '')
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي')
    s = re.sub(r'[^ء-ي\s]', ' ', s)
    return re.sub(r'\s+',' ',s).strip()

def tanzil(yol):
    ws=[]
    for sat in open(yol,encoding="utf-8"):
        p=sat.rstrip("\n").split("|")
        if len(p)<3 or not p[0].isdigit(): continue
        ws += norm_ar(p[2]).split()
    return ws

def dosya_jeton(yol):
    return [w for sat in open(yol,encoding="utf-8") for w in sat.split()]

KOR = {
 "Kuran (Tanzil Uthmani)": tanzil("tz-uthmani.txt"),
 "Kuran (Tanzil Simple)" : tanzil("tz-simple.txt"),
 "Buhari (tam metin)"    : dosya_jeton("bukhari_tam.txt"),
 "Buhari (yalniz matn)"  : dosya_jeton("bukhari_matn.txt"),
}
for k,v in KOR.items(): print(f"{k:<26}{len(v):>10,} jeton")

def bloklar(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]

def dagilim(bl, feats):
    prof=[]
    for b in bl:
        c=Counter(b); L=len(b); prof.append([c[f]/L for f in feats])
    k=len(feats)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    d=[sum(abs(z[a][j]-z[b][j]) for j in range(k))/k
       for a in range(len(z)) for b in range(a+1,len(z))]
    return statistics.mean(d)

print("\n### 1 · KORPUS ICI DAGILIM (ayni dil, ayni ozellik kumesi)\n")
SONUC={}
for qad, bad in [("Kuran (Tanzil Uthmani)","Buhari (tam metin)"),
                 ("Kuran (Tanzil Uthmani)","Buhari (yalniz matn)"),
                 ("Kuran (Tanzil Simple)", "Buhari (tam metin)")]:
    allw = KOR[qad] + KOR[bad]
    feats=[w for w,_ in Counter(allw).most_common(TOPF)]
    dq=dagilim(bloklar(KOR[qad]),feats); db=dagilim(bloklar(KOR[bad]),feats)
    SONUC[(qad,bad)]=(dq,db)
    print(f"  {qad:<24} {dq:.3f}   ({len(bloklar(KOR[qad]))} blok)")
    print(f"  {bad:<24} {db:.3f}   ({len(bloklar(KOR[bad]))} blok)")
    print(f"     oran {dq/db:.3f}  ->  Kur'an %{(1-dq/db)*100:.0f} daha homojen\n")

print("### 2 · BOYUT KONTROLU (Buhari, Kur'an buyuklugune indirgenmis)\n")
for qad, bad in [("Kuran (Tanzil Uthmani)","Buhari (tam metin)"),
                 ("Kuran (Tanzil Uthmani)","Buhari (yalniz matn)")]:
    q=KOR[qad]; bu=KOR[bad]
    allw=q+bu; feats=[w for w,_ in Counter(allw).most_common(TOPF)]
    nb=len(bloklar(q)); need=nb*CH
    dq=dagilim(bloklar(q),feats)
    runs=[]
    for _ in range(200):
        s=random.randrange(0,len(bu)-need)
        runs.append(dagilim(bloklar(bu[s:s+need]),feats))
    m=statistics.mean(runs); sd=statistics.pstdev(runs)
    lo=sorted(runs)[int(.025*len(runs))]; hi=sorted(runs)[int(.975*len(runs))]
    z=(dq-m)/sd
    p=(sum(1 for r in runs if r<=dq)+1)/(len(runs)+1)
    print(f"  {bad}")
    print(f"     Kur'an: {len(q):,} jeton -> {nb} blok | karsi korpus {len(bu):,} jeton")
    print(f"     Kur'an ic dagilim        : {dq:.3f}")
    print(f"     ayni buyuklukte dilim x200: ort {m:.3f}  sd {sd:.3f}  %95 [{lo:.3f}, {hi:.3f}]")
    print(f"     z = {z:+.1f}   p = {p:.4f}   altinda mi: {'EVET' if dq<lo else 'HAYIR'}\n")
