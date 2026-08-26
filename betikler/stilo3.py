# -*- coding: utf-8 -*-
"""BICIMSEL KISIT KONTROLU.
Dort karsilastirma, hepsi Arapca, ayni ozellik kumesi, ayni blok boyu:
  A) Kur'an                     — tek ses? + kafiye kisiti
  B) Buhari                     — cok ravi, nesir (kisitsiz)
  C) Cok sair, klasik donemler  — cok yazar + vezin/kafiye kisiti  <-- KRITIK KONTROL
  D) Tek sair (el-Mutenebbi/el-Buhturi) — tek yazar + kisit        <-- ALT SINIR
"""
import pickle, statistics, random, re
from collections import Counter
import parse as P
random.seed(19)
C=pickle.load(open('corpora2.pkl','rb')); S=pickle.load(open('siir.pkl','rb'))
CH=2500; TOPF=150
KLASIK={'العصر العباسي','العصر الأموي','العصر الجاهلي','المخضرمين','العصر الأندلسي','العصر الفاطمي'}

def poem_words(idxs):
    out=[]
    for i in idxs:
        vs=S['poem verses'][i]
        if not vs: continue
        out.extend(P.norm_ar(' '.join(vs)).split())
    return out

klasik_idx=[i for i,e in enumerate(S['poet era']) if e in KLASIK]
random.shuffle(klasik_idx)
cok_sair=poem_words(klasik_idx[:6000])
tek=[i for i,p in enumerate(S['poet name']) if p=='البحتري']
tek_sair=poem_words(tek)
q=[w for _,_,t in C['Kuran'] for w in t.split()]
bu=[w for _,_,t in C['Buhari'] for w in t.split()]
print(f"Kur'an {len(q):,} | Buhari {len(bu):,} | cok-sair {len(cok_sair):,} ({len(klasik_idx[:6000])} siir) | tek-sair(Buhturi) {len(tek_sair):,}")

feats=[w for w,_ in Counter(q+bu[:200000]+cok_sair[:200000]).most_common(TOPF)]
def blk(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]
def disp(bl):
    prof=[]
    for b in bl:
        c=Counter(b); L=len(b); prof.append([c[f]/L for f in feats])
    k=len(feats)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    return statistics.mean([sum(abs(z[a][j]-z[b][j]) for j in range(k))/k
                            for a in range(len(z)) for b in range(a+1,len(z))])
NB=len(blk(q)); need=NB*CH
def esit_boy(ws,lab):
    if len(ws)<need: return None
    runs=[disp(blk(ws[s:s+need])) for s in
          [random.randrange(0,len(ws)-need) for _ in range(60)]]
    return statistics.mean(runs), statistics.pstdev(runs)
print(f"\nHepsi {NB} blok x {CH} jeton, ayni {TOPF} ozellik, 60 tekrar\n")
print(f"{'korpus':<44}{'Delta':>9}{'sd':>8}")
print(f"{'A · Kuran':<44}{disp(blk(q)):>9.3f}{'—':>8}")
for lab,ws in [('B · Buhari (cok ravi, NESIR)',bu),
               ('C · Cok sair, klasik (cok yazar, KAFIYELI)',cok_sair),
               ('D · Tek sair: el-Buhturi (tek yazar, KAFIYELI)',tek_sair)]:
    r=esit_boy(ws,lab)
    print(f"{lab:<44}{r[0]:>9.3f}{r[1]:>8.3f}" if r else f"{lab:<44}{'yetersiz':>9}")
