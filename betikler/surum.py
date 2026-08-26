# -*- coding: utf-8 -*-
"""SURUM HASSASIYETI: Arapca (Tanzil uthmani vs simple) + Ibranice (WLC vs MAM/Halep)."""
import json, re, urllib.request, urllib.parse, random, os, pickle, time
from collections import Counter
from math import comb
import parse as P
random.seed(19)

# ---------- Arapca: Tanzil iki imla ----------
def load_tz(f):
    out=[]
    for ln in open(f, encoding='utf-8'):
        ln=ln.strip()
        if not ln or ln.startswith('#'): continue
        out.append(('x',0,P.norm_ar(ln)))
    return out

# ---------- Ibranice: Sefaria MAM ----------
SEF = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","I Samuel","II Samuel",
"I Kings","II Kings","Isaiah","Jeremiah","Ezekiel","Hosea","Joel","Amos","Obadiah","Jonah","Micah",
"Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Psalms","Proverbs","Job","Song of Songs",
"Ruth","Lamentations","Ecclesiastes","Esther","Daniel","Ezra","Nehemiah","I Chronicles","II Chronicles"]
TAG=re.compile(r'<[^>]+>')
def load_mam():
    if os.path.exists('mam.pkl'): return pickle.load(open('mam.pkl','rb'))
    out=[]
    for i,b in enumerate(SEF,1):
        u=('https://www.sefaria.org/api/v3/texts/'+urllib.parse.quote(b)
           +'?version=hebrew|'+urllib.parse.quote('Miqra according to the Masorah'))
        try:
            d=json.load(urllib.request.urlopen(u, timeout=60))
            t=d['versions'][0]['text']
        except Exception as e:
            print('  atlandi', b, e); continue
        for ci,ch in enumerate(t,1):
            if isinstance(ch,str): ch=[ch]
            for vi,v in enumerate(ch,1):
                if isinstance(v,list): v=' '.join(v)
                out.append((i,f'{ci}.{vi}', P.norm_he(TAG.sub(' ', v))))
        print(f'  {b}: {len(t)} bolum', flush=True)
    pickle.dump(out, open('mam.pkl','wb')); return out

S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
def fams(verses):
    freq=Counter(w for _,_,t in verses for w in t.split()); nw=sum(freq.values())
    top=freq.most_common(TOPN); cs=Counter(c for _,c in top); lo,hi=min(cs),max(cs)
    Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin); null=[]
    for _ in range(8000):
        t=0
        for s in Sin:
            w=max(1,int(s*0.2)); cand=[x for x in range(max(lo,s-w),min(hi,s+w)+1) if x!=s]
            t+=cs[random.choice(cand)] if cand else 0
        null.append(t)
    m=sum(null)/len(null); p=(sum(1 for x in null if x>=obs)+1)/8001
    byc=Counter(c for _,c in top); pairs=sum(comb(n,2) for n in byc.values() if n>=2)
    hp=sum(n for n in byc.values() if n>=2)
    return nw,obs,m,p,pairs,100*hp/500

C=pickle.load(open('corpora.pkl','rb'))
print("Sefaria MAM indiriliyor...")
mam=load_mam()
tests=[('Kur\'an — risan/Hafs (temel)', C['Kuran']),
       ('Kur\'an — Tanzil Uthmani',     load_tz('tz-uthmani.txt')),
       ('Kur\'an — Tanzil Simple',      load_tz('tz-simple.txt')),
       ('Tanah — WLC/Leningrad (temel)',C['Tanah']),
       ('Tanah — MAM/Halep',            mam)]
print(f"\n{'sürüm':<32}{'kelime':>9}{'A gözl.':>9}{'A boş':>8}{'A p':>8}{'B çift':>9}{'B %':>7}")
for lab, v in tests:
    nw,obs,m,p,pairs,pct = fams(v)
    print(f"{lab:<32}{nw:>9,}{obs:>9}{m:>8.1f}{p:>8.3f}{pairs:>9,}{pct:>6.1f}%")
