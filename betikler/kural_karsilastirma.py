# -*- coding: utf-8 -*-
"""Toplama kurali duyarliligi: dort kural, ayni kalemler.

K-021: Bu betik kendi kalem kopyasini tutuyordu ve o kopya K-016
ONCESI durumda kalmisti (Dye -0.45; K-016'nin sildigi "Mekanizma/ortak
hata yok" +0.20 hala icindeydi; Gilliot, Azar ve "Yazili Arapca kanal"
kalemleri hic yoktu). Sonucta 08-ON §4-EK tablosunu bayat degerlerle
uretiyordu. Artik kanonik tabloyu import ediyor.
"""
from bayes_protokol import bf_eff, basabas_onsel, grup_L as _g  # K-061
from kalemler import M
RHO, CAP = 0.3, 2.0

# (ad, L, kaynak_grubu) — kanonik tablodan turetilir, kopya tutulmaz.
K = {k: [(ad, L, grup) for ad, L, _bant, grup in v] for k, v in M.items()}
def clamp(x): return max(-CAP, min(CAP, x))

def mevcut(items, rho=RHO):      # baskin + rho*digerleri
    return clamp(_g([L for _,L,_ in items], rho))
def isaret(items, rho=RHO):      # isarete gore ayir
    v=[L for _,L,_ in items]
    return clamp(_g([x for x in v if x<0],rho) + _g([x for x in v if x>0],rho))
def kaynak(items, rho=RHO):      # KAYNAGA gore grupla  <-- ilkesel olan
    g={}
    for _,L,s in items: g.setdefault(s,[]).append(L)
    return clamp(sum(_g(v,rho) for v in g.values()))
def ham(items, rho=RHO):         # indirim yok
    return clamp(sum(L for _,L,_ in items))

KURALLAR=[("Mevcut (baskin+0.3*digerleri)",mevcut),
          ("Isarete gore ayrik",isaret),
          ("KAYNAGA gore gruplu",kaynak),
          ("Ham toplam (indirim yok)",ham)]

print(f"{'Kume':<22}"+"".join(f"{n[:20]:>22}" for n,_ in KURALLAR))
tot={n:0.0 for n,_ in KURALLAR}
for k,items in K.items():
    row=f"{k:<22}"
    for n,f in KURALLAR:
        v=f(items); tot[n]+=v; row+=f"{v:>+22.3f}"
    print(row)
print("-"*(22+22*len(KURALLAR)))
print(f"{'TOPLAM L':<22}"+"".join(f"{tot[n]:>+22.3f}" for n,_ in KURALLAR))
print(f"{'Basabas onsel':<22}"+"".join(f"{basabas_onsel(bf_eff(tot[n]))*100:>21.1f}%" for n,_ in KURALLAR))
vals=[tot[n] for n,_ in KURALLAR]
print(f"\nARALIK: L = [{min(vals):+.3f}, {max(vals):+.3f}]  -> basabas onsel "
      f"[{basabas_onsel(bf_eff(max(vals)))*100:.1f}%, {basabas_onsel(bf_eff(min(vals)))*100:.1f}%]")
print(f"Hicbir kuralda isaret donmuyor: {all(v<0 for v in vals)}")

# kaynak-gruplu kuralda 03/05/11 uca cekilirse?
print("\n### KAYNAGA GORE GRUPLU kuralda kume bazli dusmanca (kaba: her kalem +0.25 kaydirilir)")
for hedef in K:
    t=0
    for k,items in K.items():
        it=[(a,(L+0.25 if k==hedef else L),s) for a,L,s in items]
        t+=kaynak(it)
    print(f"  {hedef:<22} L={t:+.3f}  {'ISARET DONER' if t>0 else 'korunur'}")
