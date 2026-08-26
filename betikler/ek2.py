# -*- coding: utf-8 -*-
import pickle, random, re
from collections import Counter
random.seed(19)
C = pickle.load(open('corpora2.pkl','rb'))
DMIN,DMAX=2,50
def els(t,ws):
    tot=0; rv=[w[::-1] for w in ws]
    for d in range(DMIN,DMAX+1):
        for i in range(d):
            s=t[i::d]
            if len(s)<3: continue
            for w in ws: tot+=s.count(w)
            for w in rv: tot+=s.count(w)
    return tot

# ---------- 1) BUHARI ELS (Arapca kontrol) ----------
AR = "الله رحمن رحيم قران محمد ابراهيم موسي عيسي مريم ادم نوح يوسف داود سليمان جنة نار ملك شيطان كتاب رسول".split()
ws=[w for _,_,t in C['Buhari'] for w in t.split()]
text=''.join(ws); obs=els(text,AR); pool=list(ws); null=[]
for _ in range(20):
    random.shuffle(pool); null.append(els(''.join(pool),AR))
m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
print(f"BUHARI (Arapca kontrol): harf={len(text):,} gercek={obs:,} bos={m:,.0f} (sd {sd:,.0f}) z={(obs-m)/sd:+.2f}")

# ---------- 2) TANAH ARTIGI TANISI ----------
BOOKS = "Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal".split()
idx = {b:i+1 for i,b in enumerate(BOOKS)}
HE = "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split()
GRUP = {'KALIP YOGUN (Lev+Num+1Chr+2Chr)': ['Lev','Num','1Chr','2Chr'],
        'SIIRSEL (Job+Ps+Prov+Eccl+Song)': ['Job','Ps','Prov','Eccl','Song']}
def rep5(words):
    g=[' '.join(words[i:i+5]) for i in range(len(words)-4)]
    c=Counter(g); rep=sum(v for v in c.values() if v>1)
    return 100*rep/len(g)
for lab, bks in GRUP.items():
    ids={idx[b] for b in bks}
    ws=[w for bi,_,t in C['Tanah'] if bi in ids for w in t.split()]
    dens=rep5(ws); text=''.join(ws)
    obs=els(text,HE); pool=list(ws); null=[]
    for _ in range(20):
        random.shuffle(pool); null.append(els(''.join(pool),HE))
    m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
    print(f"{lab}")
    print(f"   kelime={len(ws):,}  tekrarlanan 5-gram yogunlugu=%{dens:.2f}")
    print(f"   gercek={obs:,}  bos={m:,.0f} (sd {sd:,.0f})  z={(obs-m)/sd:+.2f}")
