# -*- coding: utf-8 -*-
"""K-086 BANT KURALI — UYGULAMA SENARYOSU (hesap, karar degil).

A sinifi: cekirdek dayanagi hic birinci elden okunmamis kalemler.
Her birinin bandina KENDI yarim genisligi kadar iki yandan ekleme yapilir.
Kayitli (gerekceli) bantlar ayrica isaretlenir — K-061 onlari muaf tutmustu.
"""
import random, copy
from bayes_protokol import bf_eff, basabas_onsel, grup_L as _g
from kalemler import M as M0

RHO, CAP = 0.3, 2.0
cl = lambda x: max(-CAP, min(CAP, x))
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

# A sinifi — cekirdek kaynagi okunmamis alti kalem
A_SINIFI = {
 "Tur donusumu":                        "Stewart JQS 2022 · Flowers JQS 2018",
 "Okuryazarlik Stein":                  "Stein 2010, Brill",
 "Medjedovic sozlu kapasite":           "Foley 2005 / SCHS 3-4, 6   [KAYITLI BANT]",
 "Patolojik model elendi":              "Aziz 2020",
}

def genislet(M, hedefler):
    out={}
    for k,v in M.items():
        yeni=[]
        for ad,L,b,s in v:
            if ad in hedefler:
                h=(b[1]-b[0])/2.0
                b=(round(b[0]-h,3), round(b[1]+h,3))
            yeni.append((ad,L,b,s))
        out[k]=yeni
    return out

def mc(M,f,n=200000,seed=7):
    r=random.Random(seed); a=[]
    for _ in range(n):
        d={k:[(x,r.uniform(b[0],b[1]),b,s) for x,L,b,s in vv] for k,vv in M.items()}
        a.append(T(d,f))
    a.sort(); return a[n//2],a[int(.05*n)],a[int(.95*n)],sum(1 for z in a if z>0)/n

M1 = genislet(M0, A_SINIFI)

print("### A SINIFI — dort kalem, bant degisimi\n")
print(f"{'Kalem':<38}{'L':>7}  {'ONCE':<16}{'SONRA':<16}  Dayanak")
for k,v in M0.items():
    for (ad,L,b,s),(ad2,L2,b2,s2) in zip(v,M1[k]):
        if ad in A_SINIFI:
            print(f"{ad[:37]:<38}{L:>+7.2f}  [{b[0]:+.2f},{b[1]:+.2f}]     [{b2[0]:+.2f},{b2[1]:+.2f}]     {A_SINIFI[ad]}")

print("\n### DORT KURAL — nokta tahminler (DEGISMEZ, cunku L'ler oynamiyor)\n")
print(f"{'':<14}"+"".join(f"{n:>16}" for n,_ in KUR))
for ad,MM in (("ONCE",M0),("SONRA",M1)):
    tot={n:T(MM,f) for n,f in KUR}
    print(f"{ad:<14}"+"".join(f"{tot[n]:>+16.3f}" for n,_ in KUR))
    print(f"{'  onsel':<14}"+"".join(f"{onsel(tot[n]):>15.1f}%" for n,_ in KUR))
tot0={n:T(M0,f) for n,f in KUR}; tot1={n:T(M1,f) for n,f in KUR}
print(f"\nALT SINIR   once %{onsel(max(tot0.values())):.1f}   sonra %{onsel(max(tot1.values())):.1f}")

print("\n### MONTE CARLO — dort kural, n=200k, ayni tohum (BURASI DEGISIYOR)\n")
print(f"{'Kural':<16}{'ortanca':>10}{'%5':>10}{'%95':>10}{'P(doner)':>11}   |   {'ortanca':>9}{'%5':>10}{'%95':>10}{'P(doner)':>11}")
for n,f in KUR:
    m0,a0,b0,p0 = mc(M0,f); m1,a1,b1,p1 = mc(M1,f)
    print(f"{n:<16}{m0:>+10.3f}{a0:>+10.3f}{b0:>+10.3f}{p0*100:>10.2f}%   |   {m1:>+9.3f}{a1:>+10.3f}{b1:>+10.3f}{p1*100:>10.2f}%")
print("\n   (sol blok = ONCE, sag blok = SONRA)")

print("\n### DUSMANCA UCLAR — butun kalemler ayni anda uca cekilirse\n")
for ad,MM in (("ONCE",M0),("SONRA",M1)):
    for yon,y in ((1,"H6 (askin) ucu"),(-1,"dogal model ucu")):
        d={k:[(x,(b[1] if yon>0 else b[0]),b,s) for x,L,b,s in vv] for k,vv in MM.items()}
        print(f"  {ad:<6}{y:<20}"+"".join(f"{T(d,f):>+12.3f}" for _,f in KUR))
