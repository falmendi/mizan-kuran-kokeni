# -*- coding: utf-8 -*-
"""03/05/11 uzlastirma hesabi — 03b + 03c + 11e + K-015 birlestirildi (K-016).

K-021: ESKI listesi DONMUS tarihsel kayittir (K-012 sonrasi durum) ve
degistirilmez — bu betigin isi "uzlastirma neyi degistirdi?" sorusuna
cevap vermek. GUNCEL taraf ise artik `kalemler.py`'den okunuyor; onceki
surumde elle kopyalanmisti ve K-018'den sonra bayatlamisti (Dye -0.30,
Azar kalemi yok). Diger bes kumenin katkilari da elle yazilmis sabitlerdi;
simdi ayni kanonik tablodan, ayni kuralla turetiliyor.
"""
from bayes_protokol import bf_eff, basabas_onsel, grup_L as _g  # K-061
from kalemler import M

RHO, CAP = 0.3, 2.0
KUME = "03/05/11 icerik"
cl = lambda x: max(-CAP, min(CAP, x))

def mevcut(it, r=RHO): return cl(_g([L for _, L, _ in it], r))
def isaret(it, r=RHO):
    v = [L for _, L, _ in it]
    return cl(_g([x for x in v if x < 0], r) + _g([x for x in v if x > 0], r))
def kaynak(it, r=RHO):
    g = {}
    for _, L, s in it: g.setdefault(s, []).append(L)
    return cl(sum(_g(v, r) for v in g.values()))
def ham(it, r=RHO): return cl(sum(L for _, L, _ in it))
KUR = [("Mevcut", mevcut), ("Isarete gore", isaret), ("Kaynaga gore", kaynak), ("Ham", ham)]

# ---- DONMUS TARIHSEL KAYIT — K-012 sonrasi, K-016 oncesi. DEGISTIRME. ----
ESKI = [("Guclu paralellikler", -0.50, "paralellik"), ("Elenen paralellikler", 0.10, "paralellik"),
        ("Recasting", -0.10, "paralellik"), ("Mekanizma/ortak hata yok", 0.20, "paralellik"),
        ("Dye Kathisma", -0.45, "Dye"), ("Sinai karsi-hucumu", 0.15, "Dye"),
        ("Epigrafik sessizlik", 0.10, "epigrafi")]

# ---- GUNCEL — kanonik tablodan, kopya tutulmaz ----
GUNCEL = [(ad, L, grup) for ad, L, _b, grup in M[KUME]]

for ad, T in (("ESKI (K-012 sonrasi — donmus tarihsel kayit)", ESKI),
              ("GUNCEL (kalemler.py; K-016 + K-018 uygulanmis)", GUNCEL)):
    print(f"\n### {ad}")
    for n, f in KUR: print(f"   {n:<14} L_kume = {f(T):+.3f}")

print("\n### GENEL TOPLAM (diger bes kume ayni kanonik tablodan, ayni kuralla)")
DIGER = {}
for n, f in KUR:
    DIGER[n] = sum(f([(ad, L, grup) for ad, L, _b, grup in v])
                   for k, v in M.items() if k != KUME)

print(f"{'Kural':<14}{'ESKI':>12}{'GUNCEL':>12}{'onsel ESKI':>13}{'onsel GUNCEL':>14}")
tv = []
for n, f in KUR:
    e = DIGER[n] + f(ESKI); y = DIGER[n] + f(GUNCEL); tv.append(y)
    print(f"{n:<14}{e:>+12.3f}{y:>+12.3f}{basabas_onsel(bf_eff(e))*100:>12.1f}%"
          f"{basabas_onsel(bf_eff(y))*100:>13.1f}%")
print(f"\nGUNCEL ARALIK: L=[{min(tv):+.3f},{max(tv):+.3f}] -> basabas onsel "
      f"[{basabas_onsel(bf_eff(max(tv)))*100:.1f}%, {basabas_onsel(bf_eff(min(tv)))*100:.1f}%]  "
      f"isaret dort kuralda da korunuyor: {all(v < 0 for v in tv)}")
