# -*- coding: utf-8 -*-
"""SURUM TESTININ IKAMESI: normalizasyon duyarliligi.
V1 = on-kayittaki normalizasyonun BIREBIR aynisi (parse.norm_ar). Dogrulama: 15 isabet uretmeli."""
import json, re, random
from collections import Counter
from math import comb
import parse as P
random.seed(19)
d = json.load(open('t_quran.json', encoding='utf-8'))
raw = [(ch, v['verse'], v['text']) for ch in map(str,range(1,115)) for v in d[ch]]

def norm(s, ta=False, keep_maqsura=False, strip_al=False):
    s = P.AR_DIAC.sub('', s)
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا')
    s = s if keep_maqsura else s.replace('ى','ي')
    if ta: s = s.replace('ة','ه')
    s = re.sub(r'[^ء-ي\s]', ' ', s); s = re.sub(r'\s+',' ',s).strip()
    if strip_al: s=' '.join(w[2:] if w.startswith('ال') and len(w)>4 else w for w in s.split())
    return s

S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
def run(verses, **kw):
    freq=Counter(w for c,v,t in verses for w in norm(t,**kw).split())
    nw=sum(freq.values()); top=freq.most_common(TOPN); cs=Counter(c for _,c in top)
    lo,hi=min(cs),max(cs); Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin)
    null=[]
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

nobas=[(c,v,t) for c,v,t in raw if not (v==1 and c not in ('1','9') and t.strip().startswith('بِسۡمِ'))]
CASES=[('V1 temel (ön-kayıt)',raw,{}), ('V2 ة→ه',raw,{'ta':True}),
       ('V3 ى ayrı tutulur',raw,{'keep_maqsura':True}), ('V4 ال eki soyulur',raw,{'strip_al':True}),
       ('V5 besmeleler çıkarılır',nobas,{})]
print(f"{'varyant':<26}{'kelime':>9}{'A gözl.':>9}{'A boş':>8}{'A p':>8}{'B çift':>9}{'B %':>7}")
for lab,vs,kw in CASES:
    nw,obs,m,p,pairs,pct = run(vs,**kw)
    print(f"{lab:<26}{nw:>9,}{obs:>9}{m:>8.1f}{p:>8.3f}{pairs:>9,}{pct:>6.1f}%")
