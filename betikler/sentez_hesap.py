# -*- coding: utf-8 -*-
"""08/10 SENTEZ — NIHAI HESAP (K-025 sonrasi) — butun duyarlilik testleri DORT KURALDA birden.
Ayricalikli 'nokta tahmin' YOK (K-025). Kalem tablosu: kalemler.py."""
import random
from bayes_protokol import bf_eff, basabas_onsel, b_yildiz, grup_L as _g  # K-061: esitlikte ortalama, tek uygulama
from kalemler import M
RHO,CAP=0.3,2.0
N_KALEM=sum(len(v) for v in M.values())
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
T=lambda d,f: sum(f(v) for v in d.values())
onsel=lambda L: basabas_onsel(bf_eff(L))*100

print("### 1 · KUME KATKILARI ve TOPLAM — dort kural")
print(f"{'Kume':<24}"+"".join(f"{n:>15}" for n,_ in KUR))
for k,v in M.items():
    print(f"{k:<24}"+"".join(f"{f(v):>+15.3f}" for _,f in KUR))
tot={n:T(M,f) for n,f in KUR}
print("-"*(24+15*4))
print(f"{'TOPLAM L':<24}"+"".join(f"{tot[n]:>+15.3f}" for n,_ in KUR))
print(f"{'Basabas onsel':<24}"+"".join(f"{onsel(tot[n]):>14.1f}%" for n,_ in KUR))
v=list(tot.values())
print(f"\nARALIK  L=[{min(v):+.3f}, {max(v):+.3f}]  basabas onsel [{onsel(max(v)):.1f}%, {onsel(min(v)):.1f}%]")
print(f"Isaret dort kuralda da korunuyor: {all(x<0 for x in v)}")
print("AYRICALIKLI NOKTA TAHMIN YOK (K-025). Tek sayi zorunluysa: ALT SINIR = %{:.1f}".format(onsel(max(v))))

print("\n### 2 · MONTE CARLO — dort kural (n=200k, ayni tohum)")
print(f"{'Kural':<16}{'ortanca':>10}{'%5':>10}{'%95':>10}{'P(doner)':>11}")
def mc(f,n=200000,seed=7):
    r=random.Random(seed); a=[]
    for _ in range(n):
        d={k:[(x,r.uniform(b[0],b[1]),b,s) for x,L,b,s in vv] for k,vv in M.items()}
        a.append(T(d,f))
    a.sort(); return a[n//2],a[int(.05*n)],a[int(.95*n)],sum(1 for z in a if z>0)/n
for n,f in KUR:
    m,q5,q95,p=mc(f); print(f"{n:<16}{m:>+10.3f}{q5:>+10.3f}{q95:>+10.3f}{p*100:>10.2f}%")

print("\n### 3 · SISTEMATIK EGILIM b* — dort kural (+ sureksizlik denetimi)")
print(f"{'Kural':<16}{'b*':>9}{'b boyunca en buyuk sicrama':>29}{'':>3}")
shift=lambda b:{k:[(x,L+b*(bb[1]-L),bb,s) for x,L,bb,s in vv] for k,vv in M.items()}
for n,f in KUR:
    L=lambda b: T(shift(b),f)
    bs,_=b_yildiz(L,adim=1e-4)
    enb=0.0; onc=L(0.0)
    for i in range(1,10001):
        c=L(i*1e-4); enb=max(enb,abs(c-onc)); onc=c
    print(f"{n:<16}{bs:>9.4f}{enb:>25.4f}   {'SUREKSIZ' if enb>0.01 else 'duzgun'}")

print("\n### 4 · KUME BAZLI DUSMANCA — dort kural (tek kume H6 ucunda)")
print(f"{'Kume':<24}"+"".join(f"{n:>15}" for n,_ in KUR))
for hedef in M:
    d={k:[(x,(b[1] if k==hedef else L),b,s) for x,L,b,s in vv] for k,vv in M.items()}
    row=f"{hedef:<24}"
    for n,f in KUR:
        t=T(d,f); row+=f"{t:>+11.3f}{'*' if t>0 else ' '}    "
    print(row)
print("  (* = isaret doner)")

print(f"\n### 5 · DUSMANCA — TUM kalemler ({N_KALEM} kalem) ayni anda uca cekilir")
for yon,ad in ((1,"H6 ucunda"),(-1,"dogal-model ucunda")):
    d={k:[(x,(b[1] if yon>0 else b[0]),b,s) for x,L,b,s in vv] for k,vv in M.items()}
    print(f"  {N_KALEM} kalem birden {ad:<22}"+"".join(f"{T(d,f):>+12.3f}" for _,f in KUR))
print(f"  (ust satir: {N_KALEM} kalemin HEPSI ayni anda hatali olsaydi)")
