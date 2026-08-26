"""Kur'an Analizi - Bayes protokolu dogrulama testi (v2).

Ilk testte bulunan acik: kume sayisi sinirsiz oldugu icin 6 kume x tavan
= 10^12 gibi savunulamaz bir Bayes faktoru uretilebiliyordu.
Cozum: model yanlis-belirtim tabani (epsilon) -> kuresel tavan |L| <= log10(1/eps).

L_j = log10 [ P(E_j | H6) / P(E_j | H_dogal_en_iyi) ]
"""

CAP_STD = 1.0    # gerekcesiz tekil tavan
CAP_MAX = 2.0    # yazili gerekce ile tekil mutlak tavan
RHO = 0.3        # kume ici korelasyon indirimi
EPS = 1e-4       # cercevenin tumuyle yanlis olma olasiligi (ayarlanabilir)


def global_cap(eps=EPS):
    """BF_eff <= 1/eps  =>  |L| <= log10(1/eps)."""
    import math
    return math.log10(1.0 / eps)


def bf_eff(L_model, eps=EPS):
    """Yakalayici (catch-all) ile duzeltilmis Bayes faktoru.
    P6 / [(1-eps)*Pn + eps*P6]  ->  1 / [(1-eps)/BF_model + eps]"""
    BF = 10 ** L_model
    return 1.0 / ((1 - eps) / BF + eps)


def cluster_L(items):
    # K-061: tek uygulama — bayes_protokol.grup_L (esitlikte ortalama;
    # eski yerel kopya ayrica ayni (ad,L) ciftini birden fazla tasiyan
    # kalemleri topluca dusuren bir dislama inceligi tasiyordu, D-08).
    from bayes_protokol import grup_L
    if not items:
        return 0.0
    L = grup_L([L for _, L in items], RHO)
    return max(-CAP_MAX, min(CAP_MAX, L))


def breakeven_prior(BF):
    return 1.0 / (BF + 1.0)


def run(model, label="", eps=EPS):
    import math
    total = 0.0
    print(f"\n=== {label} ===")
    for cname, items in model.items():
        Lc = cluster_L(items)
        total += Lc
        detay = ", ".join(f"{a}:{L:+.2f}" for a, L in items)
        print(f"  {cname:<32} L={Lc:+.2f}   [{detay}]")
    BFe = bf_eff(total, eps)
    Le = math.log10(BFe)
    p = breakeven_prior(BFe)
    print(f"  {'HAM log10 BF':<32} {total:+.2f}   (kuresel tavan +/-{global_cap(eps):.1f})")
    print(f"  {'DUZELTILMIS log10 BF (eps=%.0e)' % eps:<32} {Le:+.2f}")
    print(f"  Bayes faktoru BF_eff = {BFe:,.4g}")
    yon = "H6 lehine" if BFe > 1 else "dogal model lehine"
    print(f"  Yon: {yon} | Basabas onsel p* = {p:.3e}  ({p*100:.4f}%)")
    return total, BFe


orta = {
    "01 Metin aktarimi":          [("radyokarbon uyumu", 0.10),
                                   ("Sana alt metin varyantlari", -0.10),
                                   ("rasm istikrari", 0.15)],
    "04 Dilsel yapi":             [("uslup tekligi", 0.60), ("tur benzersizligi", 0.40)],
    "04 Sayisal yapi":            [("on-kayitli test", 0.00)],
    "03/05/11 Icerik paralelligi":[("Gec Antik motif ortakligi", -0.80),
                                   ("Suryani anlati izleri", -0.50)],
    "06/07 Biyografik imkanlar":  [("okuryazarlik/erisim", 0.50),
                                   ("H5 deha+samimiyet", -0.60)],
    "09 Bilimsel temalar":        [("guclu ornekler", 0.30)],
}
run(orta, "ORTA (temel) kalibrasyon")

dusmanca = {
    "01 Metin aktarimi":          [("radyokarbon uyumu", 0.00),
                                   ("Sana alt metin varyantlari", -0.30),
                                   ("rasm istikrari", 0.00)],
    "04 Dilsel yapi":             [("uslup tekligi", 0.10), ("tur benzersizligi", 0.00)],
    "04 Sayisal yapi":            [("on-kayitli test", -0.20)],
    "03/05/11 Icerik paralelligi":[("Gec Antik motif ortakligi", -1.00),
                                   ("Suryani anlati izleri", -0.80)],
    "06/07 Biyografik imkanlar":  [("okuryazarlik/erisim", 0.00),
                                   ("H5 deha+samimiyet", -1.00)],
    "09 Bilimsel temalar":        [("guclu ornekler", 0.00)],
}
run(dusmanca, "DUSMANCA kalibrasyon (isaret testi)")

sisirme = {"tek kume": [(f"kanit{i}", 2.0) for i in range(12)]}
run(sisirme, "SUISTIMAL 1: 12 x tavan, tek kume")

sisirme2 = {f"kume{i}": [(f"k{i}", 2.0)] for i in range(6)}
run(sisirme2, "SUISTIMAL 2: 6 kume, hepsi tavanda (eps=1e-4 devrede)")

print("\n=== EPSILON DUYARLILIGI (ham L = +12.0 senaryosu) ===")
for e in (1e-2, 1e-3, 1e-4, 1e-6):
    import math
    b = bf_eff(12.0, e)
    print(f"  eps={e:<8.0e} -> BF_eff={b:>12,.4g}  log10={math.log10(b):+.2f}"
          f"  p*={breakeven_prior(b):.3e}")

print("\n=== TORNADO (orta kalibrasyon; kume tek tek cikarilir) ===")
base_L = sum(cluster_L(v) for v in orta.values())
rows = [(c, sum(cluster_L(v) for k, v in orta.items() if k != c) - base_L) for c in orta]
for cname, d in sorted(rows, key=lambda r: -abs(r[1])):
    print(f"  {cname:<32} cikarilirsa log10 BF degisimi: {d:+.2f}")
