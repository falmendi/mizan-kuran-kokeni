#!/usr/bin/env python3
"""
Kur'an Analizi - Bayes hesaplayicisi (Yontem El Kitabi v1.0, bolum 8)

Kullanim:
    python3 bayes_protokol.py                # ornek girdiyle calisir
    from bayes_protokol import rapor         # kendi girdinle cagir

L_j = log10 [ P(E_j | H6) / P(E_j | en guclu dogal model) ]
  pozitif -> H6 lehine   |   negatif -> dogal model lehine
"""
from __future__ import annotations
import math

CAP_TEKIL_STD = 1.0     # gerekcesiz tekil tavan
CAP_TEKIL_MAX = 2.0     # yazili gerekce ile tekil tavan
CAP_KUME = 2.0          # kume tavani
RHO = 0.3               # kume ici korelasyon indirimi
EPS_VARSAYILAN = 1e-4   # model yanlis-belirtim tabani

KUMELER = [
    "01 metin aktarimi",
    "04 dil",
    "04 sayisal",
    "03/05/11 icerik paralelligi",
    "06/07 biyografik",
    "09 bilimsel temalar",
]


def grup_L(vals: list[float], rho: float = RHO) -> float:
    """Baskin + rho*digerleri — TEK ORTAK UYGULAMA (K-061).

    K-061 esitlik kurali: birden cok kalem ayni en buyuk |L|'yi tasiyorsa
    'baskin' tanimsizdir; deger, esit adaylarin HER BIRI baskin sayilarak
    hesaplanan degerlerin ORTALAMASIDIR. Boylece kural liste sirasindan
    bagimsizdir (permutasyon degismezligi). Ayni-degerli esitliklerde
    ortalama tekil secimle ozdestir; kural yalniz zit isaretli esitlikte
    fark yaratir (bugunku tabloda tek ornek: kaynak kuralinin 'Dye' grubu,
    Dye -0.15 / Sinai +0.15 -> grup 0.000; K-047 oncesi boyle bir esitlik
    hic yoktu, denetim D-01 bularak kurali ilan ettirdi).

    K-020/K-021 dersi geregi bu fonksiyon butun betiklerce import edilir;
    kimse kendi kopyasini tutmaz.
    """
    if not vals:
        return 0.0
    m = max(abs(v) for v in vals)
    doms = [i for i, v in enumerate(vals) if abs(v) == m]
    S = sum(vals)
    return sum(vals[i] + rho * (S - vals[i]) for i in doms) / len(doms)


def kume_L(items: list[tuple[str, float]]) -> float:
    """items: [(ad, L_j)] -> kume toplami (baskin + rho*digerleri; esitlikte K-061)."""
    if not items:
        return 0.0
    for ad, L in items:
        if abs(L) > CAP_TEKIL_MAX:
            raise ValueError(f"Tekil tavan asildi: {ad} = {L:+.2f} (max {CAP_TEKIL_MAX})")
    L = grup_L([L for _, L in items])
    return max(-CAP_KUME, min(CAP_KUME, L))


def bf_eff(L_ham: float, eps: float = EPS_VARSAYILAN) -> float:
    """Yakalayici terimle duzeltilmis Bayes faktoru; ust sinir 1/eps."""
    BF = 10 ** L_ham
    return 1.0 / ((1 - eps) / BF + eps)


def basabas_onsel(BF: float) -> float:
    """posterior = 0.5 icin gereken onsel olasilik."""
    return 1.0 / (BF + 1.0)


def rapor(model: dict[str, list[tuple[str, float]]],
          baslik: str = "", eps: float = EPS_VARSAYILAN) -> dict:
    bilinmeyen = [k for k in model if k not in KUMELER]
    if bilinmeyen:
        raise ValueError(f"Kume listesi sabittir. Taninmayan: {bilinmeyen}")

    print(f"\n{'='*70}\n{baslik}\n{'='*70}")
    toplam = 0.0
    for ad in KUMELER:
        items = model.get(ad, [])
        Lc = kume_L(items)
        toplam += Lc
        detay = ", ".join(f"{a}:{L:+.2f}" for a, L in items) or "-"
        print(f"  {ad:<30} L={Lc:+.2f}  [{detay}]")

    BFe = bf_eff(toplam, eps)
    Le = math.log10(BFe)
    p = basabas_onsel(BFe)
    kirpildi = " (KURESEL TAVAN DEVREDE)" if abs(Le - toplam) > 0.01 else ""
    print(f"  {'-'*66}")
    print(f"  Ham log10 BF            : {toplam:+.2f}")
    print(f"  Duzeltilmis (eps={eps:.0e}) : {Le:+.2f}{kirpildi}")
    print(f"  Bayes faktoru BF_eff    : {BFe:,.4g}")
    yon = "H6 lehine" if BFe > 1 else ("notr" if abs(BFe - 1) < 1e-9 else "dogal model lehine")
    print(f"  Yon                     : {yon}")
    print(f"  Basabas onsel p*        : {p:.3e}  ({p*100:.4f}%)")
    print(f"    -> Onsel inanci p*'dan yuksek olan okur 50%'nin ustune cikar.")
    return {"L_ham": toplam, "L_eff": Le, "BF": BFe, "p_yildiz": p}


def tornado(model, eps=EPS_VARSAYILAN):
    print("\n--- TORNADO (kume tek tek cikarilir) ---")
    taban = sum(kume_L(model.get(k, [])) for k in KUMELER)
    satir = []
    for c in model:
        L2 = sum(kume_L(model.get(k, [])) for k in KUMELER if k != c)
        satir.append((c, L2 - taban))
    for c, d in sorted(satir, key=lambda r: -abs(r[1])):
        print(f"  {c:<30} log10 BF degisimi: {d:+.2f}")
    ceviren = [c for c, d in satir if (taban >= 0) != ((taban + d) >= 0)]
    if ceviren:
        print(f"  UYARI: su kume(ler) cikarilinca sonucun isareti degisiyor -> KIRILGAN: {', '.join(ceviren)}")


def dusmanca_test(orta, dusmanca, eps=EPS_VARSAYILAN):
    a = sum(kume_L(orta.get(k, [])) for k in KUMELER)
    b = sum(kume_L(dusmanca.get(k, [])) for k in KUMELER)
    print("\n--- SAGLAMLIK KARARI ---")
    print(f"  Orta kalibrasyon  : log10 BF = {a:+.2f}")
    print(f"  Dusmanca          : log10 BF = {b:+.2f}")
    saglam = (a >= 0) == (b >= 0)
    print(f"  KARAR: {'SAGLAM (isaret korundu)' if saglam else 'SAGLAM DEGIL (isaret degisti)'}")
    return saglam


def eps_duyarlilik(L_ham):
    print("\n--- EPSILON DUYARLILIGI ---")
    for e in (1e-2, 1e-3, 1e-4):
        b = bf_eff(L_ham, e)
        print(f"  eps={e:.0e} -> BF_eff={b:>12,.4g}  log10={math.log10(b):+.2f}"
              f"  p*={basabas_onsel(b):.3e}")


def b_yildiz(L_fn, adim: float = 0.001, ust: float = 1.0):
    """Sistematik egilim esigi b*: TUM kalemler ayni anda kendi bandinin
    b kadarini H6 ucuna dogru kayarsa, isaret ilk hangi b'de doner?

    L_fn(b) -> toplam L. Ince tarama kullanilir, ikiye bolme DEGIL:
    toplama kurali sureksizdir (K-013 — baskin kalem rol degistirince
    kume degeri sicriyor), dolayisiyla L(b) monoton varsayilamaz.

    K-021: bu fonksiyon eklenmeden once `sentez_hesap.py` 1/100'luk,
    `model_durumu.py` 1/20'lik izgara kullaniyordu ve ayni esigi
    0.34 / 0.35 diye iki farkli sayiyla raporluyorlardi. Tek kaynak.

    Doner: (b_yildiz, L(b_yildiz)) — hic donmuyorsa (None, None).
    """
    n = int(round(ust / adim))
    for i in range(n + 1):
        b = i * adim
        t = L_fn(b)
        if t > 0:
            return b, t
    return None, None


if __name__ == "__main__":
    # ORNEK GIRDI - gercek katsayi degildir, yalnizca bicim gostergesidir.
    orta = {
        "01 metin aktarimi":           [("radyokarbon uyumu", 0.10),
                                        ("Sana alt metin varyantlari", -0.10),
                                        ("rasm istikrari", 0.15)],
        "04 dil":                      [("uslup tekligi", 0.60), ("tur benzersizligi", 0.40)],
        "04 sayisal":                  [("on-kayitli test", 0.00)],
        "03/05/11 icerik paralelligi": [("Gec Antik motif ortakligi", -0.80),
                                        ("Suryani anlati izleri", -0.50)],
        "06/07 biyografik":            [("okuryazarlik/erisim", 0.50),
                                        ("H5 deha+samimiyet", -0.60)],
        "09 bilimsel temalar":         [("guclu ornekler", 0.30)],
    }
    dusmanca = {
        "01 metin aktarimi":           [("radyokarbon uyumu", 0.00),
                                        ("Sana alt metin varyantlari", -0.30),
                                        ("rasm istikrari", 0.00)],
        "04 dil":                      [("uslup tekligi", 0.10), ("tur benzersizligi", 0.00)],
        "04 sayisal":                  [("on-kayitli test", -0.20)],
        "03/05/11 icerik paralelligi": [("Gec Antik motif ortakligi", -1.00),
                                        ("Suryani anlati izleri", -0.80)],
        "06/07 biyografik":            [("okuryazarlik/erisim", 0.00),
                                        ("H5 deha+samimiyet", -1.00)],
        "09 bilimsel temalar":         [("guclu ornekler", 0.00)],
    }
    r = rapor(orta, "ORNEK: orta (temel) kalibrasyon")
    tornado(orta)
    rapor(dusmanca, "ORNEK: dusmanca kalibrasyon")
    dusmanca_test(orta, dusmanca)
    eps_duyarlilik(r["L_ham"])
