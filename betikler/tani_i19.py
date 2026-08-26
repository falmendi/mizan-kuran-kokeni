# -*- coding: utf-8 -*-
"""I-19 tanisi: sureksizlik nereye bulasiyor?"""
import random, bayes_protokol as bp
from bayes_protokol import grup_L as _g  # K-061
from kalemler import M
RHO,CAP=0.3,2.0
cl=lambda x:max(-CAP,min(CAP,x))
def mevcut(it,r=RHO): return cl(_g([L for _,L,_,_ in it],r))
def isaret(it,r=RHO):
    v=[L for _,L,_,_ in it]; return cl(_g([x for x in v if x<0],r)+_g([x for x in v if x>0],r))
def kaynak(it,r=RHO):
    g={}
    for _,L,_,s in it: g.setdefault(s,[]).append(L)
    return cl(sum(_g(v,r) for v in g.values()))
def ham(it,r=RHO): return cl(sum(L for _,L,_,_ in it))
KUR=[("Mevcut",mevcut),("Isarete gore",isaret),("Kaynaga gore",kaynak),("Ham",ham)]
def shift(b): return {k:[(a,L+b*(bb[1]-L),bb,s) for a,L,bb,s in v] for k,v in M.items()}

print("### 1 · SUREKSIZLIK TARAMASI — b in [0,1], adim 1e-4, en buyuk sicrama")
for ad,f in KUR:
    L=lambda b: sum(f(v) for v in shift(b).values())
    enb=0.0; yer=None; onc=L(0.0)
    for i in range(1,10001):
        b=i*1e-4; cur=L(b)
        if abs(cur-onc)>enb: enb, yer = abs(cur-onc), b
        onc=cur
    bs,_=bp.b_yildiz(L, adim=1e-4)
    print(f"  {ad:<14} en buyuk sicrama={enb:.4f} (b={yer:.4f})   b*={bs:.4f}")

print("\n### 2 · MONTE CARLO — DORT KURALIN HEPSINDE (n=200k, ayni tohum)")
def mc(f, n=200000, seed=7):
    r=random.Random(seed); vals=[]
    for _ in range(n):
        d={k:[(a, r.uniform(bb[0],bb[1]), bb, s) for a,L,bb,s in v] for k,v in M.items()}
        vals.append(sum(f(v) for v in d.values()))
    vals.sort()
    return vals[n//2], vals[int(.05*n)], vals[int(.95*n)], sum(1 for v in vals if v>0)/n
print(f"  {'Kural':<14}{'ortanca':>10}{'%5':>10}{'%95':>10}{'P(donme)':>11}")
for ad,f in KUR:
    m,q5,q95,p=mc(f)
    print(f"  {ad:<14}{m:>+10.3f}{q5:>+10.3f}{q95:>+10.3f}{p*100:>10.2f}%")

print("\n### 3 · BASKINLIK MARJI (b=0) — dominant kalem ne kadar kolay el degistirir?")
for k,v in M.items():
    a=sorted(((abs(L),ad,L,bb) for ad,L,bb,s in v), reverse=True)
    if len(a)<2: print(f"  {k:<22} tek kalem"); continue
    (m1,ad1,L1,b1),(m2,ad2,L2,b2)=a[0],a[1]
    ic = (b1[0]<=-m2 or b1[1]>=m2) and (abs(b2[0])>=m1 or abs(b2[1])>=m1)
    print(f"  {k:<22} baskin={ad1[:28]:<28} |L|={m1:.2f}  ikinci |L|={m2:.2f}  marj={m1-m2:.2f}"
          f"  {'<-- BANTLAR ICINDE EL DEGISTIREBILIR' if m1-m2<=0.15 else ''}")

print("\n### 4 · MC'de baskin kalem kac kez degisiyor (mevcut kural, n=50k)")
r=random.Random(7); say={k:0 for k in M}
for _ in range(50000):
    for k,v in M.items():
        merkez=max(range(len(v)), key=lambda i: abs(v[i][1]))
        cek=[r.uniform(bb[0],bb[1]) for _,L,bb,s in v]
        yeni=max(range(len(cek)), key=lambda i: abs(cek[i]))
        if yeni!=merkez: say[k]+=1
for k,c in say.items():
    print(f"  {k:<22} {c/50000*100:5.1f}% cekiliste baskin kalem merkezdekinden FARKLI")
