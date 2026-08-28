---
title: "04c · Sayısal ve Analiz Betikleri — tam arşiv"
proje: kuran-analizi
bolum: "04"
tur: veri
durum: hazir
tags: [kume-04, sayisal]
frontmatter-karari: K-063
---

# 04c · Sayısal ve Analiz Betikleri — tam arşiv
**Amaç:** oturum konteyneri geçicidir; bu dosya bütün analiz betiklerini kalıcı olarak taşır.
Betikler ayrıca yayın paketinin `betikler/` klasöründe çalıştırılabilir hâlde duruyor.
Korpusun nasıl yeniden kurulacağı: `DEVIR-NOTU.md` §3.

---

## `bayes_protokol.py`

```python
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


def kume_L(items: list[tuple[str, float]]) -> float:
    """items: [(ad, L_j)] -> kume toplami."""
    if not items:
        return 0.0
    for ad, L in items:
        if abs(L) > CAP_TEKIL_MAX:
            raise ValueError(f"Tekil tavan asildi: {ad} = {L:+.2f} (max {CAP_TEKIL_MAX})")
    i_dom = max(range(len(items)), key=lambda i: abs(items[i][1]))
    rest = sum(L for i, (_, L) in enumerate(items) if i != i_dom)
    L = items[i_dom][1] + RHO * rest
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
```

## `bayes_protokol_test.py`

```python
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
    if not items:
        return 0.0
    dom = max(items, key=lambda x: abs(x[1]))
    rest = sum(L for ad, L in items if (ad, L) != dom)
    L = dom[1] + RHO * rest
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
```

## `model_durumu.py`

```python
# -*- coding: utf-8 -*-
"""08-ON model durumu: konsolide kalem tablosu + bant on-kaydi + duyarlilik."""
from bayes_protokol import kume_L, bf_eff, basabas_onsel, RHO, CAP_KUME

# Bant kurali: derece hem GENISLIGI hem BUYUKLUK TAVANINI belirler.
# Zayif bir kalem, hangi yone cekilirse cekilsin buyuk bir katsayi tasiyamaz.
YARIM = {"S":0.10, "A":0.15, "B":0.25, "C":0.15, "D":0.00}
TAVAN = {"S":0.60, "A":0.50, "B":0.45, "C":0.15, "D":0.00}

def bant(L, derece, kayitli=None, sifira_zorla=False):
    if kayitli: return tuple(kayitli)          # kayitli bantlar gerekcesiyle konmus, dokunulmaz
    h, c = YARIM[derece], TAVAN[derece]
    lo, hi = max(-c, L-h), min(c, L+h)
    if derece=="D" or (L==0.0 and sifira_zorla):
        lo=hi=0.0
    return (round(lo,3), round(hi,3))

# (ad, L, derece, kayitli_bant, bant_0_0_mu)
KALEMLER = {
"01 metin aktarimi": [
 ("C14 + rasm istikrari / tek yazili arketip (van Putten B1, Sidky B2)", 0.20,"A",None,False),
 ("San'a' C-1 non-Uthmani varyantlari",                                 -0.10,"S",None,False),
 ("Grafiti: anlam varyanti sifir; 24 sure; K.Urdun %8 (Imbert 2000)",    0.15,"B",None,False),
 ("Grafiti: peygamberi figur gelisimi + acimlamalar + bicim varyantlari",-0.10,"B",None,False),
 ("Imbert'in ters-etki hipotezi",                                       -0.05,"C",None,False),
],
"04 dil": [
 ("van Putten: Hicazi lehce delili (20 izoglos, kafiyeyle teyitli)",     0.15,"A",None,False),
 ("Aramice katman ARKAIK, Suryanice degil",                             0.15,"A",None,False),
 ("Stilometri: ayirt edici gucu YOK (kendi kontrolumuz)",               0.00,"A",None,True),
 ("I'caz doktrini gec: argu:man kaldirildi, veri eklenmedi",            0.00,"D",None,True),
 ("Tur: onceki turlerin donusturulmesi",                               -0.10,"C",None,False),
],
"04 sayisal": [
 ("On-kayitli test + pertu:rbasyon stres testi (p=0.747) — NULL",       0.00,"S",None,True),
],
"03/05/11 icerik paralelligi": [
 ("Guclu paralellikler (Ibrahim-putlar, Sanhedrin 4:5, IGT)",          -0.50,"A",(-0.80,-0.30),False),
 ("Elenen paralellikler (besik, karga/PRE, Targum Seni, 7 gok)",        0.10,"A",None,False),
 ("Dye: Q19/Kathisma provenans argumani",                              -0.30,"B",None,False),
 ("Epigrafik sessizlik kontrol testi + tektanricilik verisi",           0.25,"A",None,False),
 ("Sinai karsi-hucumu (fetih kaygisi yok, Bekke, Habesce)",             0.20,"B",None,False),
 ("Sistematik teolojik yeniden duzenleme (recasting)",                 -0.10,"C",None,False),
 ("Aktarim mekanizmasi + ortak hata kaniti YOK",                        0.20,"B",None,False),
],
"06/07 biyografik": [
 ("Ummi: hicbir yone kanit vermiyor (anlam kilidi)",                    0.00,"A",None,True),
 ("Hicaz okuryazarlik kisiti (Stein) — H5'e dokunmuyor",                0.10,"C",None,False),
 ("Sozlu kompozisyon kapasitesi (Medjedovic 13.326 dize)",             -0.35,"B",(-0.60,-0.15),False),
 ("Aleyhte pasajlar / samimiyet — H5 karsisinda ATIL",                  0.00,"A",None,False),
 ("'Uygun vahiy' (33:37, 33:50, Buhari 4788)",                         -0.25,"B",(-0.50,-0.10),False),
 ("Kaynak temeli (Peters) — simetrik",                                  0.00,"A",None,True),
 ("Patolojik model elendi (Aziz 2020)",                                 0.10,"B",None,False),
],
"09 bilimsel temalar": [
 ("Embriyoloji semasi donemde mevcut (Galen + Sergius 536 + Talmud)",  -0.30,"A",None,False),
 ("Kilitli kozmoloji donemin YD kozmografyasini paylasiyor",           -0.30,"A",None,False),
 ("Sekiz iddia kova C/B — Kova A=0 uc metinde de (taban oran, 11)",     0.00,"S",None,True),
 ("86:7 anatomik uyusmazlik (tur indirimi uygulanmis)",                -0.10,"B",(-0.30,0.00),False),
 ("Bucaille/Moore + yontemsel asimetri  [K-005: -0.10 -> 0.00]",        0.00,"A",None,True),
 ("Katade'nin gelenek-ici yasagi — uc gelenekte de var (11)",           0.00,"S",None,True),
],
}

def kume_listesi(uc=None, rho=RHO):
    """uc=None orta; uc='H1' en pozitif; uc='H5' en negatif."""
    out={}
    for k, items in KALEMLER.items():
        v=[]
        for ad,L,d,kb,z in items:
            lo,hi = bant(L,d,kb,z)
            v.append((ad, hi if uc=="H1" else lo if uc=="H5" else L))
        out[k]=v
    return out

def _kume_L(items, rho):
    if not items: return 0.0
    i=max(range(len(items)), key=lambda i: abs(items[i][1]))
    rest=sum(L for j,(_,L) in enumerate(items) if j!=i)
    return max(-CAP_KUME, min(CAP_KUME, items[i][1]+rho*rest))

def calistir(uc, etiket, rho=RHO, ayrinti=False):
    d=kume_listesi(uc,rho); t=0
    if ayrinti: print(f"\n=== {etiket} ===")
    for k,v in d.items():
        L=_kume_L(v,rho); t+=L
        if ayrinti: print(f"  {k:30s} ham={sum(x[1] for x in v):+.3f}  L={L:+.3f}")
    BF=bf_eff(t)
    print(f"{etiket:44s} L={t:+.3f}  BF={BF:7.4f}  basabas onsel={basabas_onsel(BF)*100:5.1f}%")
    return t

if __name__=="__main__":
    print("### BANT ON-KAYDI — kalem kalem\n")
    for k,items in KALEMLER.items():
        print(f"-- {k}")
        for ad,L,d,kb,z in items:
            lo,hi=bant(L,d,kb,z)
            print(f"   {L:+.2f}  [{lo:+.2f},{hi:+.2f}]  {d}{' KAYITLI' if kb else ' yeni'}  {ad[:62]}")
    print()
    m=calistir(None,"ORTA (nokta tahmin)",ayrinti=True)
    print()
    calistir("H1","DUSMANCA -> H1 lehine (dogru yon, K-006)")
    calistir("H5","DUSMANCA -> H5 lehine (simetri icin)")
    print("\n### RHO DUYARLILIGI (korelasyon indirimi — 01b seffaflik notu)")
    for r in (0.0,0.15,0.3,0.5,1.0):
        calistir(None,f"  rho={r:.2f}",rho=r)
    print("\n### TORNADO (orta, rho=0.3)")
    d=kume_listesi(None)
    for k in d:
        t=sum(_kume_L(v,RHO) for kk,v in d.items() if kk!=k)
        print(f"  {k:30s} cikarilirsa toplam={t:+.3f}  {'ISARET DONER' if t>0 else 'isaret korunur'}")

# ---------- MONTE CARLO ve SISTEMATIK EGILIM ----------
import random, statistics as st
from bayes_protokol import RHO as _R

def _bantli():
    out={}
    for k,items in KALEMLER.items():
        out[k]=[(ad,L,*bant(L,d,kb,z)) for ad,L,d,kb,z in items]
    return out

def toplam_from(d, rho=_R):
    return sum(_kume_L([(a,v) for a,v in v2], rho) for v2 in d.values())

def mc(n=200000, seed=7):
    rnd=random.Random(seed); B=_bantli(); vals=[]
    for _ in range(n):
        d={k:[(ad, rnd.uniform(lo,hi)) for ad,L,lo,hi in v] for k,v in B.items()}
        vals.append(toplam_from(d))
    vals.sort()
    p_poz=sum(1 for v in vals if v>0)/n
    q=lambda p: vals[int(p*n)]
    print(f"\n### MONTE CARLO — kalemler bandi icinde BAGIMSIZ ve duzgun dagilimli (n={n:,})")
    print(f"  ortanca L = {vals[n//2]:+.3f}   %5-%95 araligi = [{q(.05):+.3f}, {q(.95):+.3f}]")
    print(f"  basabas onsel %5-%95 = [{basabas_onsel(bf_eff(q(.95)))*100:.1f}%, "
          f"{basabas_onsel(bf_eff(q(.05)))*100:.1f}%]")
    print(f"  P(L > 0)  yani isaretin donme olasiligi = {p_poz*100:.3f}%")

def sistematik():
    """Her kalem ayni oranda (b) kendi H1-ucuna cekilirse: isaret hangi b'de doner?"""
    B=_bantli()
    print("\n### SISTEMATIK EGILIM — TEK ortak sapma katsayisi b, TUM kalemlere ayni anda")
    print("  b=0 orta tahmin, b=1 her kalem H1-ucunda (31 kalemin hepsi ayni yonde hatali)")
    esik=None
    for b in [i/20 for i in range(0,21)]:
        d={k:[(ad, L + b*(hi-L)) for ad,L,lo,hi in v] for k,v in B.items()}
        t=toplam_from(d)
        if esik is None and t>0: esik=b
        if abs(b*20 - round(b*20))<1e-9 and round(b*20)%2==0:
            print(f"  b={b:.2f}  L={t:+.3f}  basabas onsel={basabas_onsel(bf_eff(t))*100:5.1f}%")
    print(f"  --> ISARET DONME ESIGI: b* ≈ {esik:.2f}  "
          f"(her katsayida bandinin ~%{esik*100:.0f}'i kadar SISTEMATIK H1-aleyhte sapma gerekiyor)")

def kume_bazli():
    print("\n### KUME BAZLI DUSMANCA — sadece TEK kume H1-ucuna cekiliyor, digerleri orta")
    B=_bantli()
    for hedef in B:
        d={k:[(ad, hi if k==hedef else L) for ad,L,lo,hi in v] for k,v in B.items()}
        t=toplam_from(d)
        print(f"  {hedef:30s} L={t:+.3f}  {'ISARET DONER' if t>0 else 'isaret korunur'}"
              f"  basabas onsel={basabas_onsel(bf_eff(t))*100:5.1f}%")

mc(); sistematik(); kume_bazli()
```

## `kural_karsilastirma.py`

```python
# -*- coding: utf-8 -*-
"""Toplama kurali duyarliligi: dort kural, ayni kalemler."""
from bayes_protokol import bf_eff, basabas_onsel
RHO, CAP = 0.3, 2.0

# (ad, L, kaynak_grubu)  — K-012 sonrasi EK degerleriyle, K-005 uygulanmis
K = {
"01 metin aktarimi": [
  ("C14+rasm arketip",        +0.20, "yazma"),
  ("San'a' C-1 varyantlari",  -0.10, "yazma"),
  ("Grafiti anlam varyanti 0",+0.15, "epigrafi"),
  ("Grafiti bicim varyantlari",-0.10,"epigrafi"),
  ("Imbert ters-etki",        -0.05, "epigrafi")],
"04 dil": [
  ("van Putten Hicazi",       +0.15, "tarihsel dilbilim"),
  ("Aramice arkaik",          +0.15, "tarihsel dilbilim"),
  ("Stilometri",               0.00, "kendi olcumumuz"),
  ("I'caz gec",                0.00, "doktrin tarihi"),
  ("Tur donusumu",            -0.10, "tur karsilastirmasi")],
"04 sayisal": [
  ("On-kayitli test",          0.00, "on-kayit")],
"03/05/11 icerik": [
  ("Guclu paralellikler",     -0.50, "paralellik kulliyati"),
  ("Elenen paralellikler",    +0.10, "paralellik kulliyati"),
  ("Recasting",               -0.10, "paralellik kulliyati"),
  ("Mekanizma/ortak hata yok",+0.20, "paralellik kulliyati"),
  ("Dye Kathisma",            -0.45, "Dye tartismasi"),
  ("Sinai karsi-hucumu",      +0.15, "Dye tartismasi"),
  ("Epigrafik sessizlik",     +0.10, "epigrafi")],
"06/07 biyografik": [
  ("Ummi",                     0.00, "anlam kilidi"),
  ("Okuryazarlik Stein",      +0.10, "epigrafi/okuryazarlik"),
  ("Medjedovic",              -0.35, "sozlu kompozisyon"),
  ("Aleyhte pasajlar",         0.00, "metin-ici samimiyet"),
  ("Uygun vahiy",             -0.25, "metin-ici samimiyet"),
  ("Kaynak temeli Peters",     0.00, "kaynak tenkidi"),
  ("Patolojik model elendi",  +0.10, "tibbi model")],
"09 bilimsel temalar": [
  ("Embriyoloji donemde",     -0.30, "donem taramasi"),
  ("Kozmoloji donemde",       -0.30, "donem taramasi"),
  ("Sekiz iddia C/B",          0.00, "anlam kilidi"),
  ("86:7 anatomik",           -0.10, "anlam kilidi"),
  ("Bucaille/Moore [K-005]",   0.00, "apolojetik literatur"),
  ("Katade",                   0.00, "gelenek-ici")],
}

def _g(vals, rho):
    if not vals: return 0.0
    i = max(range(len(vals)), key=lambda i: abs(vals[i]))
    return vals[i] + rho*sum(v for j,v in enumerate(vals) if j!=i)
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
```

## `uzlastirma_03.py`

```python
# -*- coding: utf-8 -*-
"""03/05/11 uzlastirilmis kalem tablosu — 03b + 03c + 11e + K-015 birlestirildi."""
from bayes_protokol import bf_eff, basabas_onsel
RHO,CAP=0.3,2.0
def _g(v,r):
    if not v: return 0.0
    i=max(range(len(v)),key=lambda i:abs(v[i]))
    return v[i]+r*sum(x for j,x in enumerate(v) if j!=i)
cl=lambda x:max(-CAP,min(CAP,x))
def mevcut(it,r=RHO): return cl(_g([L for _,L,_ in it],r))
def isaret(it,r=RHO):
    v=[L for _,L,_ in it]; return cl(_g([x for x in v if x<0],r)+_g([x for x in v if x>0],r))
def kaynak(it,r=RHO):
    g={}
    for _,L,s in it: g.setdefault(s,[]).append(L)
    return cl(sum(_g(v,r) for v in g.values()))
def ham(it,r=RHO): return cl(sum(L for _,L,_ in it))
KUR=[("Mevcut",mevcut),("Isarete gore",isaret),("Kaynaga gore",kaynak),("Ham",ham)]

ESKI=[("Guclu paralellikler",-0.50,"paralellik"),("Elenen paralellikler",0.10,"paralellik"),
      ("Recasting",-0.10,"paralellik"),("Mekanizma/ortak hata yok",0.20,"paralellik"),
      ("Dye Kathisma",-0.45,"Dye"),("Sinai karsi-hucumu",0.15,"Dye"),
      ("Epigrafik sessizlik",0.10,"epigrafi")]

YENI=[("Paralellik kulliyati (kova 3; taban oran +0.10 ve ortak-hata tavani +0.20 icinde)",-0.30,"paralellik"),
      ("Recasting (D10 askida, C5-C6 ayakta)",                                            -0.10,"paralellik"),
      ("Dye: Q19 provenans + tetralemma/formation",                                       -0.30,"Dye"),
      ("Sinai karsi-hucumu",                                                              +0.15,"Dye"),
      ("Gilliot: informant/targum tezi (YENI)",                                           -0.15,"Gilliot informant"),
      ("Epigrafik sessizlik + tektanricilik",                                             +0.10,"epigrafi"),
      ("Yazili Arapca Hiristiyan kanali belgelenmemis - Tamer (YENI)",                    +0.10,"Arapca yazili kanal"),
      ("'Hata/karisiklik' konumunun terki - argu:man kalkti, veri eklenmedi",              0.00,"alan durumu")]

for ad,T in (("ESKI (K-012 sonrasi)",ESKI),("YENI (uzlastirilmis)",YENI)):
    print(f"\n### {ad}")
    for n,f in KUR: print(f"   {n:<14} L_kume = {f(T):+.3f}")

print("\n### GENEL TOPLAM (diger bes kume sabit)")
DIGER={"Mevcut":0.170+0.165+0.0-0.365-0.420,"Isarete gore":0.100+0.095+0.0-0.295-0.420,
       "Kaynaga gore":0.275+0.095+0.0-0.400-0.490,"Ham":0.100+0.200+0.0-0.400-0.700}
print(f"{'Kural':<14}{'ESKI':>12}{'YENI':>12}{'onsel ESKI':>13}{'onsel YENI':>13}")
tv=[]
for n,f in KUR:
    e=DIGER[n]+f(ESKI); y=DIGER[n]+f(YENI); tv.append(y)
    print(f"{n:<14}{e:>+12.3f}{y:>+12.3f}{basabas_onsel(bf_eff(e))*100:>12.1f}%{basabas_onsel(bf_eff(y))*100:>12.1f}%")
print(f"\nYENI ARALIK: L=[{min(tv):+.3f},{max(tv):+.3f}] -> basabas onsel "
      f"[{basabas_onsel(bf_eff(max(tv)))*100:.1f}%, {basabas_onsel(bf_eff(min(tv)))*100:.1f}%]  "
      f"isaret dort kuralda da korunuyor: {all(v<0 for v in tv)}")
```

## `sentez_hesap.py`

```python
# -*- coding: utf-8 -*-
"""08/10 SENTEZ — nihai hesap. Pozitif L = H6 (askin kaynak) lehine."""
from bayes_protokol import bf_eff, basabas_onsel
import random
RHO,CAP=0.3,2.0
def _g(v,r):
    if not v: return 0.0
    i=max(range(len(v)),key=lambda i:abs(v[i]))
    return v[i]+r*sum(x for j,x in enumerate(v) if j!=i)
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

# (ad, L, bant, kaynak_grubu)
M={
"01 metin aktarimi":[
 ("C14+rasm arketip",+0.20,(0.05,0.35),"yazma"),("San'a' C-1",-0.10,(-0.20,0.0),"yazma"),
 ("Grafiti anlam varyanti 0",+0.15,(-0.10,0.40),"epigrafi"),
 ("Grafiti bicim varyantlari",-0.10,(-0.35,0.15),"epigrafi"),
 ("Imbert ters-etki",-0.05,(-0.15,0.15),"epigrafi")],
"04 dil":[
 ("van Putten Hicazi",+0.15,(0.0,0.30),"tarihsel dilbilim"),("Aramice arkaik",+0.15,(0.0,0.30),"tarihsel dilbilim"),
 ("Stilometri (kendi olcumumuz)",0.0,(0.0,0.0),"kendi olcumumuz"),("I'caz gec",0.0,(0.0,0.0),"doktrin"),
 ("Tur donusumu",-0.10,(-0.15,0.15),"tur")],
"04 sayisal":[("On-kayitli test — NULL",0.0,(0.0,0.0),"on-kayit")],
"03/05/11 icerik":[
 ("Paralellik kulliyati (kova 3)",-0.30,(-0.55,-0.10),"paralellik"),
 ("Recasting",-0.10,(-0.15,0.15),"paralellik"),
 ("Azar < Ibranice Elizer (baskin gorus) YENI",-0.10,(-0.25,0.0),"isim turetmesi"),
 ("Dye Q19 provenans+formation [Sana'a 1]",-0.20,(-0.40,-0.05),"Dye"),
 ("Sinai karsi-hucumu",+0.15,(-0.10,0.40),"Dye"),
 ("Gilliot informant/targum",-0.15,(-0.40,0.10),"Gilliot"),
 ("Epigrafik sessizlik",+0.10,(-0.05,0.25),"epigrafi"),
 ("Yazili Arapca kanal belgelenmemis",+0.10,(-0.15,0.35),"Arapca kanal"),
 ("'Hata/karisiklik' terki",0.0,(0.0,0.0),"alan")],
"06/07 biyografik":[
 ("Ummi",0.0,(0.0,0.0),"anlam kilidi"),("Okuryazarlik Stein",+0.10,(-0.05,0.15),"epigrafi"),
 ("Medjedovic sozlu kapasite",-0.35,(-0.60,-0.15),"sozlu kompozisyon"),
 ("Aleyhte pasajlar (H5'e atil)",0.0,(-0.15,0.15),"metin-ici"),
 ("Uygun vahiy",-0.25,(-0.50,-0.10),"metin-ici"),
 ("Kaynak temeli Peters",0.0,(0.0,0.0),"kaynak tenkidi"),
 ("Patolojik model elendi",+0.10,(-0.15,0.35),"tibbi")],
"09 bilimsel temalar":[
 ("Embriyoloji donemde mevcut",-0.30,(-0.45,-0.15),"donem taramasi"),
 ("Kozmoloji donemde mevcut",-0.30,(-0.45,-0.15),"donem taramasi"),
 ("Kova A=0 uc metinde de",0.0,(0.0,0.0),"anlam kilidi"),
 ("86:7 anatomik",-0.10,(-0.30,0.0),"anlam kilidi"),
 ("Bucaille/Moore [K-005]",0.0,(0.0,0.0),"apolojetik"),
 ("Katade",0.0,(0.0,0.0),"gelenek-ici")],
}
def topla(M,f): return sum(f(v) for v in M.values())
def uc(M,yon):  # yon=+1 H6 lehine, -1 dogal model lehine
    return {k:[(a,(b[1] if yon>0 else b[0]),b,s) for a,L,b,s in v] for k,v in M.items()}

print("### 1 · NIHAI HESAP — dort toplama kurali")
print(f"{'Kural':<16}{'L_toplam':>11}{'BF_eff':>10}{'basabas onsel':>16}")
tv=[]
for n,f in KUR:
    t=topla(M,f); tv.append(t)
    print(f"{n:<16}{t:>+11.3f}{bf_eff(t):>10.4f}{basabas_onsel(bf_eff(t))*100:>15.1f}%")
print(f"\nARALIK  L=[{min(tv):+.3f}, {max(tv):+.3f}]  basabas onsel "
      f"[{basabas_onsel(bf_eff(max(tv)))*100:.1f}%, {basabas_onsel(bf_eff(min(tv)))*100:.1f}%]")

print("\n### 2 · KUME KATKILARI (mevcut kural)")
for k,v in M.items(): print(f"  {k:<24}{mevcut(v):>+8.3f}")

print("\n### 3 · DUSMANCA — TUM kalemler H6 ucunda (31 kalem ayni anda hatali)")
for n,f in KUR:
    t=topla(uc(M,+1),f)
    print(f"  {n:<16}{t:>+8.3f}  {'ISARET DONER' if t>0 else 'korunur'}")
print("   (simetri icin) TUM kalemler dogal-model ucunda:")
for n,f in KUR:
    print(f"  {n:<16}{topla(uc(M,-1),f):>+8.3f}")

print("\n### 4 · KUME BAZLI DUSMANCA (mevcut kural, sadece o kume H6 ucunda)")
for hedef in M:
    MM={k:([(a,b[1],b,s) for a,L,b,s in v] if k==hedef else v) for k,v in M.items()}
    t=topla(MM,mevcut)
    print(f"  {hedef:<24}{t:>+8.3f}  {'ISARET DONER' if t>0 else 'korunur'}")

print("\n### 5 · MONTE CARLO (bagimsiz, duzgun, n=200k, mevcut kural)")
rnd=random.Random(11); vals=[]
for _ in range(200000):
    MM={k:[(a,rnd.uniform(*b),b,s) for a,L,b,s in v] for k,v in M.items()}
    vals.append(topla(MM,mevcut))
vals.sort(); n=len(vals); q=lambda p: vals[int(p*n)]
print(f"  ortanca L={vals[n//2]:+.3f}  %5-%95=[{q(.05):+.3f},{q(.95):+.3f}]")
print(f"  basabas onsel %5-%95=[{basabas_onsel(bf_eff(q(.95)))*100:.1f}%, {basabas_onsel(bf_eff(q(.05)))*100:.1f}%]")
print(f"  P(L>0) = {sum(1 for v in vals if v>0)/n*100:.3f}%")

print("\n### 6 · SISTEMATIK EGILIM b* (tum kalemler ayni anda H6 ucuna dogru)")
esik=None
for i in range(0,101):
    b=i/100
    MM={k:[(a,L+b*(bb[1]-L),bb,s) for a,L,bb,s in v] for k,v in M.items()}
    t=topla(MM,mevcut)
    if esik is None and t>0: esik=b
    if i%20==0: print(f"  b={b:.2f}  L={t:+.3f}  onsel={basabas_onsel(bf_eff(t))*100:5.1f}%")
print(f"  --> b* = {esik:.2f}")
```

## `parse.py`

```python
# -*- coding: utf-8 -*-
"""04-A deneyi: uc kulliyati on-kayittaki normalizasyona gore ayristirir."""
import json, re, os, unicodedata, pickle

# ---------- ARAPCA ----------
AR_DIAC = re.compile(r'[ً-ْٰـۖ-ࣰۭ-ࣿٓ-ٕٖ-ٟ]')
def norm_ar(s):
    s = AR_DIAC.sub('', s)
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا')
    s = s.replace('ى','ي')
    s = re.sub(r'[^ء-ي\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def load_quran():
    d = json.load(open('t_quran.json', encoding='utf-8'))
    verses = []
    for ch in range(1, 115):
        for v in d[str(ch)]:
            verses.append((ch, v['verse'], norm_ar(v['text'])))
    return verses

# ---------- IBRANICE ----------
HE_DIAC = re.compile(r'[֑-ׇ]')
FINALS = {'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}
def norm_he(s):
    s = HE_DIAC.sub('', s)
    s = s.replace('/', '')          # morfem ayiricisi kaldirilir (kelime = tam bicim)
    s = s.replace('־', ' ')    # maqqef = kelime ayirici
    s = ''.join(FINALS.get(c, c) for c in s)
    s = re.sub(r'[^א-ת\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

BOOKS = "Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal".split()
def load_tanakh():
    verses = []
    vre = re.compile(r'<verse osisID="([^"]+)">(.*?)</verse>', re.S)
    wre = re.compile(r'<w[^>]*>(.*?)</w>', re.S)
    for bi, b in enumerate(BOOKS, 1):
        x = open(f'wlc/{b}.xml', encoding='utf-8').read()
        for osis, body in vre.findall(x):
            words = [norm_he(w) for w in wre.findall(body)]
            txt = ' '.join(w for w in words if w)
            parts = osis.split('.')
            verses.append((bi, f"{parts[1]}.{parts[2]}" if len(parts) > 2 else osis, txt))
    return verses

# ---------- YUNANCA ----------
def norm_gr(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace('ς', 'σ')
    s = re.sub(r'[^α-ω\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def load_nt():
    verses, cur, buf = [], None, []
    with open('nestle-mat.txt', encoding='utf-8-sig') as f:
        next(f)
        for line in f:
            p = line.rstrip('\n').split('\t')
            if len(p) < 2: continue
            bcv, tok = p[0], norm_gr(p[1])
            if bcv != cur:
                if cur: verses.append((cur.split()[0], cur, ' '.join(buf)))
                cur, buf = bcv, []
            if tok: buf.append(tok)
    if cur: verses.append((cur.split()[0], cur, ' '.join(buf)))
    return verses

if __name__ == '__main__':
    C = {'Kuran': load_quran(), 'Tanah': load_tanakh(), 'YeniAhit': load_nt()}
    for k, v in C.items():
        w = sum(len(t.split()) for _, _, t in v)
        L = sum(len(t.replace(' ', '')) for _, _, t in v)
        print(f'{k:<9} ayet={len(v):>6}  kelime={w:>7}  harf={L:>8}')
        print(f'          ornek: {v[0][2][:70]}')
    pickle.dump(C, open('corpora.pkl','wb'))
```

## `aile_abc.py`

```python
# -*- coding: utf-8 -*-
"""Aile A, B, C - on-kayit v1.0"""
import pickle, random, json
from collections import Counter
from math import comb

random.seed(19)   # tekrarlanabilirlik
C = pickle.load(open('corpora.pkl','rb'))
S = [7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]
TOPN = 500
OUT = {}

print("="*74); print("AILE A - 'anlamli sayi' isabetleri (ilk 500 kelime bicimi)"); print("="*74)
for name, verses in C.items():
    freq = Counter(w for _,_,t in verses for w in t.split())
    top = freq.most_common(TOPN)
    counts = [c for _,c in top]
    lo, hi = min(counts), max(counts)
    Sin = [s for s in S if lo <= s <= hi]
    hits = [(w,c) for w,c in top if c in S]
    # BOS MODEL: ayni buyuklukte, ayni araliktan rastgele "anlamli sayi" kumeleri
    null = []
    for _ in range(10000):
        Srand = random.sample(range(lo, hi+1), len(Sin))
        null.append(sum(1 for _,c in top if c in Srand))
    mean = sum(null)/len(null)
    p = sum(1 for x in null if x >= len(hits))/len(null)
    print(f"\n{name}: frekans araligi {lo}-{hi} | araliktaki S elemani: {len(Sin)}")
    print(f"  GOZLENEN isabet: {len(hits)}   |  BOS MODEL ortalamasi: {mean:.2f}   |  p = {p:.4f}")
    print(f"  isabetler: {[(w,c) for w,c in hits][:8]}")
    OUT[name] = {'A': {'hits': len(hits), 'null_mean': mean, 'p': p,
                       'range': [lo,hi], 'S_in_range': len(Sin),
                       'examples': [[w,c] for w,c in hits[:10]]}}

print("\n"+"="*74); print("AILE B - birebir esit frekansli kelime ciftleri"); print("="*74)
for name, verses in C.items():
    freq = Counter(w for _,_,t in verses for w in t.split())
    top = freq.most_common(TOPN)
    byc = Counter(c for _,c in top)
    pairs = sum(comb(n,2) for n in byc.values() if n>=2)
    has_partner = sum(n for n in byc.values() if n>=2)
    print(f"\n{name}: ilk {TOPN} bicim icinde")
    print(f"  birebir esit frekansli CIFT sayisi : {pairs:,}")
    print(f"  en az bir 'esi' olan bicim sayisi  : {has_partner} / {TOPN}  (%{100*has_partner/TOPN:.1f})")
    big = sorted([(c,n) for c,n in byc.items() if n>=4], reverse=True)[:3]
    print(f"  ornek: frekans {big[0][0]} olan {big[0][1]} ayri kelime" if big else "")
    OUT[name]['B'] = {'pairs': pairs, 'has_partner': has_partner, 'topn': TOPN,
                      'pct': 100*has_partner/TOPN}

print("\n"+"="*74); print("AILE C - 19'a ve 7'ye bolunebilirlik (12 toplulastirma)"); print("="*74)
for name, verses in C.items():
    chapters = {}
    for ch, v, t in verses:
        chapters.setdefault(ch, []).append(t)
    nch = len(chapters)
    tot_v = len(verses)
    tot_w = sum(len(t.split()) for _,_,t in verses)
    tot_l = sum(len(t.replace(' ','')) for _,_,t in verses)
    aggs = {
        'toplam ayet': tot_v, 'toplam kelime': tot_w, 'toplam harf': tot_l,
        'bolum sayisi': nch,
        'bolum no toplami': sum(range(1,nch+1)),
        'bolum basina ayet toplami': sum(len(v) for v in chapters.values()),
        'bolum no + ayet sayisi toplami': sum(i+len(v) for i,v in enumerate(chapters.values(),1)),
        'ilk bolum kelime': len(' '.join(list(chapters.values())[0]).split()),
        'son bolum kelime': len(' '.join(list(chapters.values())[-1]).split()),
        'ort ayet uzunlugu (yuvarlak)': round(tot_w/tot_v),
        'benzersiz kelime bicimi': len(set(w for _,_,t in verses for w in t.split())),
        'ayet+bolum toplami': tot_v + nch,
    }
    d19 = [k for k,v in aggs.items() if v % 19 == 0]
    d7  = [k for k,v in aggs.items() if v % 7 == 0]
    print(f"\n{name}: 12 toplulastirma")
    print(f"  19'a bolunen: {len(d19)}/12 (beklenen 0.63)  {d19}")
    print(f"  7'ye bolunen : {len(d7)}/12 (beklenen 1.71)  {d7}")
    OUT[name]['C'] = {'n':12, 'div19':len(d19), 'div7':len(d7),
                      'exp19':12/19, 'exp7':12/7,
                      'which19':d19, 'which7':d7, 'aggs':aggs}

json.dump(OUT, open('sonuc_abc.json','w'), ensure_ascii=False, indent=1)
print("\n[sonuc_abc.json yazildi]")
```

## `aile_a_duzeltme.py`

```python
# -*- coding: utf-8 -*-
"""AILE A - DUZELTILMIS BOS MODEL.
Sorun: S kumesi kucuk sayi agirlikli; frekans dagilimi da (Zipf) kucuk sayilarda yigiliyor.
Duzduzgun araliktan cekilen rastgele kume haksiz bir karsilastirma yapiyordu.
Duzeltme: BUYUKLUK-ESLESTIRILMIS bos model - her s icin s'nin +-%20 penceresinden rastgele sayi.
Soru artik dogru: '365' ozel mi, yoksa 358 veya 371 de ayni isi gorur mu?
"""
import pickle, random, json
from collections import Counter
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))
S = [7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]
TOPN, NSIM = 500, 20000
OUT = {}
print("="*74); print("AILE A - DUZELTILMIS (buyukluk-eslestirilmis bos model)"); print("="*74)
for name, verses in C.items():
    freq = Counter(w for _,_,t in verses for w in t.split())
    top = freq.most_common(TOPN)
    cset = Counter(c for _,c in top)
    lo, hi = min(cset), max(cset)
    Sin = [s for s in S if lo <= s <= hi]
    obs = sum(cset[s] for s in Sin)
    null = []
    for _ in range(NSIM):
        tot = 0
        for s in Sin:
            w = max(1, int(s*0.2))
            cand = [x for x in range(max(lo, s-w), min(hi, s+w)+1) if x != s]
            tot += cset[random.choice(cand)] if cand else 0
        null.append(tot)
    mean = sum(null)/len(null)
    p = (sum(1 for x in null if x >= obs)+1)/(NSIM+1)
    print(f"\n{name}: aralik {lo}-{hi} | test edilen S elemani: {len(Sin)}")
    print(f"  GOZLENEN : {obs}")
    print(f"  BOS MODEL: ortalama {mean:.2f}  (buyukluk-eslestirilmis komsu sayilar)")
    print(f"  p = {p:.4f}   {'-> ANLAMLI DEGIL' if p>0.05 else '-> ham p<0.05, Bonferroni sonrasi bakilacak'}")
    OUT[name] = {'obs':obs,'null_mean':mean,'p_raw':p,'S_in':len(Sin),'range':[lo,hi]}
print("\n" + "-"*74)
print("Bonferroni: 3 metin x 4 aile = 12 test -> esik 0.05/12 = 0.0042")
for k,v in OUT.items():
    print(f"  {k:<9} ham p={v['p_raw']:.4f}  duzeltilmis p={min(1,v['p_raw']*12):.4f}  "
          f"{'ANLAMLI DEGIL' if v['p_raw']*12>0.05 else 'ANLAMLI'}")
json.dump(OUT, open('sonuc_a_duzeltilmis.json','w'), ensure_ascii=False, indent=1)

print("\n" + "="*74); print("AILE C - BAGIMLILIK DENETIMI"); print("="*74)
print("Kuran'in 19'a bolunen iki toplulastirmasi BAGIMSIZ DEGIL:")
print("  bolum sayisi        = 114 = 19 x 6")
print("  bolum no toplami    = 1+2+...+114 = 114x115/2 = 6555 = 19 x 345")
print("  -> Ikincisi birincinin MATEMATIKSEL SONUCU: 114=19k ise toplam da 19'un katidir.")
print("  -> Gercek bagimsiz isabet: 2 degil, 1/12. Beklenen 0.63. Fark yok.")
```

## `aile_d.py`

```python
# -*- coding: utf-8 -*-
"""AILE D - Esit aralikli harf dizileri (ELS / 'Bible Code'). McKay yontemi.
Bos model: ayni metnin HARF DUZEYINDE karistirilmis kopyalari."""
import pickle, random, json, time
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))

# --- KELIME LISTELERI: sonuclardan once sabitlendi (on-kayit s.5, Aile D) ---
WORDS = {
 'Kuran': "الله رحمن رحيم قران محمد ابراهيم موسي عيسي مريم ادم نوح يوسف داود سليمان جنة نار ملك شيطان كتاب رسول".split(),
 'Tanah': "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split(),
 'YeniAhit': "ιησουσ χριστοσ θεοσ κυριοσ πνευμα πετροσ παυλοσ μαρια ιωαννησ αγγελοσ βασιλεια σωτηρ αποστολοσ εκκλησια σταυροσ αναστασισ ευαγγελιον αμαρτια δικαιοσυνη αγαπη".split(),
}
DMIN, DMAX, NSHUF = 2, 50, 30

def els_hits(text, words):
    tot = 0
    rev = [w[::-1] for w in words]
    for d in range(DMIN, DMAX+1):
        for i in range(d):
            s = text[i::d]
            if len(s) < 3: continue
            for w in words: tot += s.count(w)
            for w in rev:   tot += s.count(w)
    return tot

OUT = {}
for name, verses in [(k,v) for k,v in C.items() if k!='Kuran']:
    text = ''.join(t.replace(' ','') for _,_,t in verses)
    words = [w for w in WORDS[name] if 3 <= len(w) <= 8]
    t0 = time.time()
    obs = els_hits(text, words)
    per = time.time()-t0
    chars = list(text)
    null = []
    for k in range(NSHUF):
        random.shuffle(chars)
        null.append(els_hits(''.join(chars), words))
    mean = sum(null)/len(null)
    sd = (sum((x-mean)**2 for x in null)/len(null))**0.5
    ge = sum(1 for x in null if x >= obs)
    p = (ge+1)/(NSHUF+1)
    z = (obs-mean)/sd if sd else 0
    print(f"\n{name}: harf={len(text):,} | {len(words)} kelime | d=2..50 | {NSHUF} permutasyon ({per:.1f}s/gecis)")
    print(f"  GERCEK metin ELS isabeti : {obs:,}")
    print(f"  KARISTIRILMIS ortalama   : {mean:,.0f}  (sd {sd:,.0f})")
    print(f"  z = {z:+.2f}   p = {p:.4f}   {'-> AYIRT EDILEMEZ' if p>0.05 else '-> FARK VAR'}")
    OUT[name] = {'obs':obs,'null_mean':mean,'null_sd':sd,'z':z,'p':p,
                 'chars':len(text),'nwords':len(words),'nshuf':NSHUF}
json.dump(OUT, open('sonuc_d2.json','w'), ensure_ascii=False, indent=1)
print("\n[sonuc_d.json yazildi]")
```

## `aile_d3.py`

```python
import pickle, random, json, time
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))
WORDS = {
 'Tanah': "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split(),
 'YeniAhit': "ιησουσ χριστοσ θεοσ κυριοσ πνευμα πετροσ παυλοσ μαρια ιωαννησ αγγελοσ βασιλεια σωτηρ αποστολοσ εκκλησια σταυροσ αναστασισ ευαγγελιον αμαρτια δικαιοσυνη αγαπη".split(),
}
DMIN,DMAX = 2,50
def els(text, words):
    tot=0; rev=[w[::-1] for w in words]
    for d in range(DMIN,DMAX+1):
        for i in range(d):
            s=text[i::d]
            if len(s)<3: continue
            for w in words: tot+=s.count(w)
            for w in rev:   tot+=s.count(w)
    return tot
OUT={}
# 1) Yunanca - harf duzeyi karistirma
name='YeniAhit'; verses=C[name]
text=''.join(t.replace(' ','') for _,_,t in verses); words=WORDS[name]
obs=els(text,words); ch=list(text); null=[]
for _ in range(30):
    random.shuffle(ch); null.append(els(''.join(ch),words))
m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
p=(sum(1 for x in null if x>=obs)+1)/31
print(f"{name}: harf={len(text):,}  gercek={obs:,}  karistirilmis={m:,.0f} (sd {sd:,.0f})  z={(obs-m)/sd:+.2f}  p={p:.4f}")
OUT[name]={'obs':obs,'null_mean':m,'null_sd':sd,'z':(obs-m)/sd,'p':p,'null_type':'harf'}

# 2) Ibranice - KELIME duzeyi karistirma (harf-ici yapiyi korur; daha muhafazakar bos model)
name='Tanah'; verses=C[name]
ws=[w for _,_,t in verses for w in t.split()]
text=''.join(ws); words=WORDS[name]
obs=els(text,words); null=[]
for _ in range(30):
    random.shuffle(ws); null.append(els(''.join(ws),words))
m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
p=(sum(1 for x in null if x>=obs)+1)/31
print(f"{name} (KELIME duzeyi karistirma): gercek={obs:,}  karistirilmis={m:,.0f} (sd {sd:,.0f})  z={(obs-m)/sd:+.2f}  p={p:.4f}")
OUT['Tanah_kelime']={'obs':obs,'null_mean':m,'null_sd':sd,'z':(obs-m)/sd,'p':p,'null_type':'kelime'}
json.dump(OUT, open('sonuc_d3.json','w'), ensure_ascii=False, indent=1)
```

## `stilo.py`

```python
# -*- coding: utf-8 -*-
"""04-B · STILOMETRI: ic homojenlik olcumu.
ON-KAYIT (sonuc gorulmeden sabitlendi):
 - Birim: 2500 jetonluk ardisik bloklar (Eder 2015 esigi)
 - Ozellik: birlesik korpusun en sik 150 jetonu, bagil frekans
 - Metrik: Burrows's Delta (z-skor uzerinden ortalama mutlak fark)
 - Olcut: korpus ICI ortalama ikili Delta = uslup dagilimi. Dusuk = homojen.
 - Ana karsilastirma: Kur'an vs Buhari (AYNI DIL, biri bilinen derleme).
 - Capraz dil karsilastirmasi yapilmaz; her dil kendi icinde degerlendirilir.
"""
import pickle, statistics
from collections import Counter
C=pickle.load(open('corpora2.pkl','rb'))
CH=2500; TOPF=150

def bloklar(verses, n=CH):
    ws=[w for _,_,t in verses for w in t.split()]
    return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]

def delta_ici(gruplar, feats):
    # her blok icin bagil frekans
    prof=[]
    for b in gruplar:
        c=Counter(b); L=len(b)
        prof.append([c[f]/L for f in feats])
    # ozellik bazinda z-skor (tum bloklar uzerinden)
    k=len(feats); mu=[]; sd=[]
    for j in range(k):
        col=[p[j] for p in prof]; m=statistics.mean(col)
        s=statistics.pstdev(col) or 1e-12; mu.append(m); sd.append(s)
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    d=[]
    for a in range(len(z)):
        for b in range(a+1,len(z)):
            d.append(sum(abs(z[a][j]-z[b][j]) for j in range(k))/k)
    return d, z

print(f"{'korpus':<26}{'blok':>6}{'ort. Delta':>12}{'medyan':>9}{'std':>8}")
sonuc={}
GRUP={'Arapca':['Kuran','Buhari'],'Ibranice':['Tanah'],'Yunanca':['YeniAhit']}
for dil, adlar in GRUP.items():
    # ozellik listesi: o dildeki tum korpuslarin birlesimi
    allw=[w for a in adlar for _,_,t in C[a] for w in t.split()]
    feats=[w for w,_ in Counter(allw).most_common(TOPF)]
    for a in adlar:
        bl=bloklar(C[a])
        if len(bl)<4: print(f"  {a}: yetersiz blok"); continue
        d,_=delta_ici(bl,feats)
        sonuc[a]=(len(bl),statistics.mean(d),statistics.median(d),statistics.pstdev(d))
        print(f"{a+' ('+dil+')':<26}{len(bl):>6}{statistics.mean(d):>12.3f}{statistics.median(d):>9.3f}{statistics.pstdev(d):>8.3f}")

print("\n--- ANA KARSILASTIRMA: ayni dil, ayni ozellik kumesi ---")
k,b = sonuc['Kuran'][1], sonuc['Buhari'][1]
print(f"  Kur'an ic dagilim : {k:.3f}")
print(f"  Buhari ic dagilim : {b:.3f}   (bilinen derleme, cok raviden)")
print(f"  oran: {k/b:.2f}  ->  Kur'an {'DAHA HOMOJEN' if k<b else 'DAHA HETEROJEN'}")
```

## `stilo2.py`

```python
# -*- coding: utf-8 -*-
"""KONTROL: Buhari, Kur'an ile AYNI BUYUKLUGE indirgenerek karsilastirilir."""
import pickle, statistics, random
from collections import Counter
random.seed(19)
C=pickle.load(open('corpora2.pkl','rb'))
CH=2500; TOPF=150
allw=[w for a in ['Kuran','Buhari'] for _,_,t in C[a] for w in t.split()]
feats=[w for w,_ in Counter(allw).most_common(TOPF)]

def bloklar_from(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]
def disp(bl):
    prof=[]
    for b in bl:
        c=Counter(b); L=len(b); prof.append([c[f]/L for f in feats])
    k=len(feats)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    d=[sum(abs(z[a][j]-z[b][j]) for j in range(k))/k for a in range(len(z)) for b in range(a+1,len(z))]
    return statistics.mean(d)

q=[w for _,_,t in C['Kuran'] for w in t.split()]
bu=[w for _,_,t in C['Buhari'] for w in t.split()]
nb=len(bloklar_from(q))
print(f"Kur'an: {len(q):,} jeton -> {nb} blok | Buhari: {len(bu):,} jeton")
dq=disp(bloklar_from(q))
print(f"\nKur'an ic dagilim: {dq:.3f}")
# Buhari'den ayni uzunlukta BITISIK dilimler
need=nb*CH
runs=[]
for _ in range(200):
    s=random.randrange(0,len(bu)-need)
    runs.append(disp(bloklar_from(bu[s:s+need])))
m=statistics.mean(runs); sd=statistics.pstdev(runs)
lo=sorted(runs)[int(.025*len(runs))]; hi=sorted(runs)[int(.975*len(runs))]
print(f"Buhari, ayni buyuklukte bitisik dilim (200 tekrar):")
print(f"   ortalama {m:.3f}  sd {sd:.3f}  %95 aralik [{lo:.3f}, {hi:.3f}]")
print(f"   Kur'an bu dagilimin altinda mi: {'EVET' if dq<lo else 'HAYIR'}  (z = {(dq-m)/sd:+.2f})")
p=(sum(1 for r in runs if r<=dq)+1)/(len(runs)+1)
print(f"   p = {p:.4f}")
# Ek: Kur'an'in kendi icinde Mekki/Medeni ayrimi dagilimi acikliyor mu?
print("\n--- Kur'an ici: uzun/kisa ayet bloklari (kronoloji vekili) ---")
vs=[(len(t.split()),t) for _,_,t in C['Kuran']]
avg=sum(x for x,_ in vs)/len(vs)
kisa=[w for L,t in vs if L<=avg for w in t.split()]
uzun=[w for L,t in vs if L>avg for w in t.split()]
for ad,ws in [('kisa ayetler (erken vekili)',kisa),('uzun ayetler (gec vekili)',uzun)]:
    bl=bloklar_from(ws)
    if len(bl)>=4: print(f"   {ad:<32} {len(bl):>3} blok  Delta={disp(bl):.3f}")
```

## `stilo3.py`

```python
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
```

## `stres.py`

```python
# -*- coding: utf-8 -*-
"""KIRAAT BOSLUGUNUN YERINE: bozunum stres testi.
Soru: Aile A ve B sonuclarini degistirmek icin metinde KAC jetonun degismesi gerekir?
Warsh'a erismeden, TUM kiraat farklarini birden kapsayan bir duyarlilik olcumu."""
import pickle, random, json
from collections import Counter
from math import comb
C=pickle.load(open('corpora.pkl','rb'))
base=[w for _,_,t in C['Kuran'] for w in t.split()]
N=len(base); vocab=list(set(base))
S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
def fam(words, rng):
    freq=Counter(words); top=freq.most_common(TOPN); cs=Counter(c for _,c in top)
    lo,hi=min(cs),max(cs); Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin)
    null=[]
    for _ in range(3000):
        t=0
        for s in Sin:
            w=max(1,int(s*0.2)); cand=[x for x in range(max(lo,s-w),min(hi,s+w)+1) if x!=s]
            t+=cs[rng.choice(cand)] if cand else 0
        null.append(t)
    m=sum(null)/len(null); p=(sum(1 for x in null if x>=obs)+1)/3001
    byc=Counter(c for _,c in top); pairs=sum(comb(n,2) for n in byc.values() if n>=2)
    hp=sum(n for n in byc.values() if n>=2)
    return obs,m,p,pairs,100*hp/500
print(f"Kur'an tabani: {N:,} jeton")
print(f"{'bozunum':<28}{'% metin':>9}{'A gözl.':>9}{'A boş':>8}{'A p':>8}{'B çift':>9}{'B %':>7}")
for k in [0, 500, 1000, 2000, 5000, 10000, 20000]:
    reps=1 if k==0 else 5
    res=[]
    for r in range(reps):
        rng=random.Random(19+r); ws=list(base)
        idx=rng.sample(range(N), k) if k else []
        for i in idx: ws[i]=rng.choice(vocab)
        res.append(fam(ws, rng))
    obs=sum(x[0] for x in res)/reps; m=sum(x[1] for x in res)/reps
    p=sum(x[2] for x in res)/reps; pr=sum(x[3] for x in res)/reps; pc=sum(x[4] for x in res)/reps
    lab=f"{k:,} jeton" + (" (temel)" if k==0 else f" x{reps}")
    print(f"{lab:<28}{100*k/N:>8.1f}%{obs:>9.1f}{m:>8.1f}{p:>8.3f}{pr:>9,.0f}{pc:>6.1f}%")
```

## `surum.py`

```python
# -*- coding: utf-8 -*-
"""SURUM HASSASIYETI: Arapca (Tanzil uthmani vs simple) + Ibranice (WLC vs MAM/Halep)."""
import json, re, urllib.request, urllib.parse, random, os, pickle, time
from collections import Counter
from math import comb
import parse as P
random.seed(19)

# ---------- Arapca: Tanzil iki imla ----------
def load_tz(f):
    out=[]
    for ln in open(f, encoding='utf-8'):
        ln=ln.strip()
        if not ln or ln.startswith('#'): continue
        out.append(('x',0,P.norm_ar(ln)))
    return out

# ---------- Ibranice: Sefaria MAM ----------
SEF = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","I Samuel","II Samuel",
"I Kings","II Kings","Isaiah","Jeremiah","Ezekiel","Hosea","Joel","Amos","Obadiah","Jonah","Micah",
"Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Psalms","Proverbs","Job","Song of Songs",
"Ruth","Lamentations","Ecclesiastes","Esther","Daniel","Ezra","Nehemiah","I Chronicles","II Chronicles"]
TAG=re.compile(r'<[^>]+>')
def load_mam():
    if os.path.exists('mam.pkl'): return pickle.load(open('mam.pkl','rb'))
    out=[]
    for i,b in enumerate(SEF,1):
        u=('https://www.sefaria.org/api/v3/texts/'+urllib.parse.quote(b)
           +'?version=hebrew|'+urllib.parse.quote('Miqra according to the Masorah'))
        try:
            d=json.load(urllib.request.urlopen(u, timeout=60))
            t=d['versions'][0]['text']
        except Exception as e:
            print('  atlandi', b, e); continue
        for ci,ch in enumerate(t,1):
            if isinstance(ch,str): ch=[ch]
            for vi,v in enumerate(ch,1):
                if isinstance(v,list): v=' '.join(v)
                out.append((i,f'{ci}.{vi}', P.norm_he(TAG.sub(' ', v))))
        print(f'  {b}: {len(t)} bolum', flush=True)
    pickle.dump(out, open('mam.pkl','wb')); return out

S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
def fams(verses):
    freq=Counter(w for _,_,t in verses for w in t.split()); nw=sum(freq.values())
    top=freq.most_common(TOPN); cs=Counter(c for _,c in top); lo,hi=min(cs),max(cs)
    Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin); null=[]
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

C=pickle.load(open('corpora.pkl','rb'))
print("Sefaria MAM indiriliyor...")
mam=load_mam()
tests=[('Kur\'an — risan/Hafs (temel)', C['Kuran']),
       ('Kur\'an — Tanzil Uthmani',     load_tz('tz-uthmani.txt')),
       ('Kur\'an — Tanzil Simple',      load_tz('tz-simple.txt')),
       ('Tanah — WLC/Leningrad (temel)',C['Tanah']),
       ('Tanah — MAM/Halep',            mam)]
print(f"\n{'sürüm':<32}{'kelime':>9}{'A gözl.':>9}{'A boş':>8}{'A p':>8}{'B çift':>9}{'B %':>7}")
for lab, v in tests:
    nw,obs,m,p,pairs,pct = fams(v)
    print(f"{lab:<32}{nw:>9,}{obs:>9}{m:>8.1f}{p:>8.3f}{pairs:>9,}{pct:>6.1f}%")
```

## `norm_test.py`

```python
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
```

## `ek.py`

```python
# -*- coding: utf-8 -*-
"""EKSIKLERI KAPATMA: (1) Arapca kontrol = Buhari  (2) surum testi = SBLGNT
   (3) Tanah artigi tanisi. Ayni on-kayit, ayni parametreler."""
import json, re, glob, pickle, random, unicodedata
from collections import Counter
from math import comb
random.seed(19)
import parse as P

# ---- Buhari (Arapca kontrol) ----
d = json.load(open('bukhari.json'))
buh = [(1, i, P.norm_ar(h['text'])) for i, h in enumerate(d['hadiths'])]

# ---- SBLGNT (surum kontrolu) ----
sbl = []
for f in sorted(glob.glob('sblgnt/*.txt')):
    bk = f.split('/')[-1][:2]
    cur, buf = None, []
    for line in open(f, encoding='utf-8'):
        p = line.split()
        if len(p) < 5: continue
        bcv, w = p[0], P.norm_gr(p[4])
        if bcv != cur:
            if cur: sbl.append((bk, cur, ' '.join(buf)))
            cur, buf = bcv, []
        if w: buf.append(w)
    if cur: sbl.append((bk, cur, ' '.join(buf)))

C = pickle.load(open('corpora.pkl','rb'))
C['Buhari'] = buh; C['YA_SBLGNT'] = sbl
pickle.dump(C, open('corpora2.pkl','wb'))
for k in ['Buhari','YA_SBLGNT']:
    v=C[k]; print(f"{k:<10} birim={len(v):>6} kelime={sum(len(t.split()) for _,_,t in v):>7} harf={sum(len(t.replace(' ','')) for _,_,t in v):>8}")

S=[7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]; TOPN=500
print("\n=== AILE A (buyukluk-eslestirilmis bos model) ===")
for name in ['Kuran','Buhari','YeniAhit','YA_SBLGNT']:
    freq=Counter(w for _,_,t in C[name] for w in t.split()); top=freq.most_common(TOPN)
    cs=Counter(c for _,c in top); lo,hi=min(cs),max(cs)
    Sin=[s for s in S if lo<=s<=hi]; obs=sum(cs[s] for s in Sin)
    null=[]
    for _ in range(20000):
        tot=0
        for s in Sin:
            w=max(1,int(s*0.2)); cand=[x for x in range(max(lo,s-w),min(hi,s+w)+1) if x!=s]
            tot+=cs[random.choice(cand)] if cand else 0
        null.append(tot)
    m=sum(null)/len(null); p=(sum(1 for x in null if x>=obs)+1)/20001
    print(f"  {name:<10} gozlenen={obs:>3}  bos={m:>6.2f}  p={p:.4f}")

print("\n=== AILE B (esit frekansli ciftler) ===")
for name in ['Kuran','Buhari','Tanah','YeniAhit','YA_SBLGNT']:
    freq=Counter(w for _,_,t in C[name] for w in t.split()); top=freq.most_common(TOPN)
    byc=Counter(c for _,c in top); pairs=sum(comb(n,2) for n in byc.values() if n>=2)
    hp=sum(n for n in byc.values() if n>=2)
    print(f"  {name:<10} cift={pairs:>6,}  esi olan={hp:>3}/500  (%{100*hp/500:.1f})")
```

## `ek2.py`

```python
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
```

## `tani.py`

```python
import pickle, random
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))
W = "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split()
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
ws_all=[w for _,_,t in C['Tanah'] for w in t.split()]
for lab, sub in [('3 harfli kelimeler', [w for w in W if len(w)==3]),
                 ('4+ harfli kelimeler', [w for w in W if len(w)>=4])]:
    if not sub: continue
    text=''.join(ws_all); obs=els(text,sub); pool=list(ws_all); null=[]
    for _ in range(20):
        random.shuffle(pool); null.append(els(''.join(pool),sub))
    m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
    print(f"{lab:<22} ({len(sub)} kelime): gercek={obs:>8,}  bos={m:>9,.0f}  z={(obs-m)/sd:+.2f}")
```

## `stilo_yeniden.py` — **K-121: künyeli korpuslarla yeniden üretim**

Korpuslar artık adresli: Kur'an **Tanzil.net** (Uthmânî + Simple, CC BY 3.0), Buhârî **LK-Hadith-Corpus** (Leeds + Kral Suud; Altammami, Atwell & Alsalka 2019; 97 bab · 7.345 hadis · 517.131 jeton; isnâd ve matn ayrı sütunlarda). Yöntem `stilo.py`/`stilo2.py`den **değiştirilmeden** alındı.

```python
# -*- coding: utf-8 -*-
"""I-80 · 04-B stilometri testinin KUNYELI korpuslarla yeniden uretimi (K-121).

ONCEKI: Kur'an = t_quran.json (kunye var), Buhari = "acik hadis korpuslari" (KUNYE YOK).
SIMDI  : Kur'an = Tanzil.net Uthmani + Simple (CC BY 3.0)
         Buhari = LK-Hadith-Corpus, Leeds Univ. + King Saud Univ.
                  (Altammami, Atwell & Alsalka 2019), Bukhari klasoru "gold standard",
                  97 bab, 7.345 hadis. Isnad ve matn AYRI sutunlarda.

Yontem 04c'deki `stilo.py` ve `stilo2.py`den DEGISTIRILMEDEN alindi:
  birim 2500 jeton · ozellik en sik 150 jeton · Burrows's Delta · korpus ICI ortalama.
"""
import re, statistics, random, json
from collections import Counter
random.seed(19)
CH=2500; TOPF=150

AR_DIAC = re.compile(r'[ً-ْٰـٓ-ٟۖ-ۭ]')
def norm_ar(s):
    s = AR_DIAC.sub('', s or '')
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي')
    s = re.sub(r'[^ء-ي\s]', ' ', s)
    return re.sub(r'\s+',' ',s).strip()

def tanzil(yol):
    ws=[]
    for sat in open(yol,encoding="utf-8"):
        p=sat.rstrip("\n").split("|")
        if len(p)<3 or not p[0].isdigit(): continue
        ws += norm_ar(p[2]).split()
    return ws

def dosya_jeton(yol):
    return [w for sat in open(yol,encoding="utf-8") for w in sat.split()]

KOR = {
 "Kuran (Tanzil Uthmani)": tanzil("tz-uthmani.txt"),
 "Kuran (Tanzil Simple)" : tanzil("tz-simple.txt"),
 "Buhari (tam metin)"    : dosya_jeton("bukhari_tam.txt"),
 "Buhari (yalniz matn)"  : dosya_jeton("bukhari_matn.txt"),
}
for k,v in KOR.items(): print(f"{k:<26}{len(v):>10,} jeton")

def bloklar(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]

def dagilim(bl, feats):
    prof=[]
    for b in bl:
        c=Counter(b); L=len(b); prof.append([c[f]/L for f in feats])
    k=len(feats)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    d=[sum(abs(z[a][j]-z[b][j]) for j in range(k))/k
       for a in range(len(z)) for b in range(a+1,len(z))]
    return statistics.mean(d)

print("\n### 1 · KORPUS ICI DAGILIM (ayni dil, ayni ozellik kumesi)\n")
SONUC={}
for qad, bad in [("Kuran (Tanzil Uthmani)","Buhari (tam metin)"),
                 ("Kuran (Tanzil Uthmani)","Buhari (yalniz matn)"),
                 ("Kuran (Tanzil Simple)", "Buhari (tam metin)")]:
    allw = KOR[qad] + KOR[bad]
    feats=[w for w,_ in Counter(allw).most_common(TOPF)]
    dq=dagilim(bloklar(KOR[qad]),feats); db=dagilim(bloklar(KOR[bad]),feats)
    SONUC[(qad,bad)]=(dq,db)
    print(f"  {qad:<24} {dq:.3f}   ({len(bloklar(KOR[qad]))} blok)")
    print(f"  {bad:<24} {db:.3f}   ({len(bloklar(KOR[bad]))} blok)")
    print(f"     oran {dq/db:.3f}  ->  Kur'an %{(1-dq/db)*100:.0f} daha homojen\n")

print("### 2 · BOYUT KONTROLU (Buhari, Kur'an buyuklugune indirgenmis)\n")
for qad, bad in [("Kuran (Tanzil Uthmani)","Buhari (tam metin)"),
                 ("Kuran (Tanzil Uthmani)","Buhari (yalniz matn)")]:
    q=KOR[qad]; bu=KOR[bad]
    allw=q+bu; feats=[w for w,_ in Counter(allw).most_common(TOPF)]
    nb=len(bloklar(q)); need=nb*CH
    dq=dagilim(bloklar(q),feats)
    runs=[]
    for _ in range(200):
        s=random.randrange(0,len(bu)-need)
        runs.append(dagilim(bloklar(bu[s:s+need]),feats))
    m=statistics.mean(runs); sd=statistics.pstdev(runs)
    lo=sorted(runs)[int(.025*len(runs))]; hi=sorted(runs)[int(.975*len(runs))]
    z=(dq-m)/sd
    p=(sum(1 for r in runs if r<=dq)+1)/(len(runs)+1)
    print(f"  {bad}")
    print(f"     Kur'an: {len(q):,} jeton -> {nb} blok | karsi korpus {len(bu):,} jeton")
    print(f"     Kur'an ic dagilim        : {dq:.3f}")
    print(f"     ayni buyuklukte dilim x200: ort {m:.3f}  sd {sd:.3f}  %95 [{lo:.3f}, {hi:.3f}]")
    print(f"     z = {z:+.1f}   p = {p:.4f}   altinda mi: {'EVET' if dq<lo else 'HAYIR'}\n")
```

## `stilo_tani.py` — **K-121: %27 → %7 düşüşünün kaynağı**

```python
# -*- coding: utf-8 -*-
"""I-80 tanisi: %27 -> %7 dususu nereden geliyor?"""
import re, statistics, random, csv, glob
from collections import Counter
random.seed(19)
csv.field_size_limit(10**7)
CH=2500; TOPF=150
AR_DIAC=re.compile(r'[ً-ْٰـٓ-ٟۖ-ۭ]')
def norm(s):
    s=AR_DIAC.sub('',s or '').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي')
    return re.sub(r'\s+',' ',re.sub(r'[^ء-ي\s]',' ',s)).strip()

isnad=[]
for f in sorted(glob.glob("Bukhari/Chapter*.csv"), key=lambda x:int(re.search(r'(\d+)',x.split('/')[-1]).group(1))):
    with open(f,encoding="utf-8-sig",newline="") as fh:
        for row in csv.DictReader(fh):
            s=norm(row.get("Arabic_Isnad",""))
            if s: isnad.append(s)
IS=[w for x in isnad for w in x.split()]
TAM=[w for sat in open("bukhari_tam.txt",encoding="utf-8") for w in sat.split()]
MAT=[w for sat in open("bukhari_matn.txt",encoding="utf-8") for w in sat.split()]
print(f"tam metin  : {len(TAM):,} jeton")
print(f"isnad      : {len(IS):,} jeton  (%{100*len(IS)/len(TAM):.0f})")
print(f"matn       : {len(MAT):,} jeton  (%{100*len(MAT)/len(TAM):.0f})")

def bl(ws,n=CH): return [ws[i:i+n] for i in range(0,len(ws)-n+1,n)]
def dag(b,f):
    prof=[]
    for x in b:
        c=Counter(x); L=len(x); prof.append([c[k]/L for k in f])
    k=len(f)
    mu=[statistics.mean([p[j] for p in prof]) for j in range(k)]
    sd=[statistics.pstdev([p[j] for p in prof]) or 1e-12 for j in range(k)]
    z=[[(p[j]-mu[j])/sd[j] for j in range(k)] for p in prof]
    return statistics.mean([sum(abs(z[a][j]-z[b2][j]) for j in range(k))/k
            for a in range(len(z)) for b2 in range(a+1,len(z))])

print("\n### isnad tek basina ne kadar dagilimli (kendi ozellik kumesinde)")
for ad,ws in [("isnad",IS),("matn",MAT),("tam",TAM)]:
    f=[w for w,_ in Counter(ws).most_common(TOPF)]
    print(f"  {ad:<6} {dag(bl(ws),f):.3f}   ({len(bl(ws))} blok)")

print("\n### DENETIM: ayni korpusun iki yarisi (olcut saglamligi)")
yar=len(MAT)//2
f=[w for w,_ in Counter(MAT).most_common(TOPF)]
print(f"  matn ilk yari  : {dag(bl(MAT[:yar]),f):.3f}")
print(f"  matn ikinci yari: {dag(bl(MAT[yar:]),f):.3f}")
```

## `stilo_tani2.py` — **K-121: özellik kümesi kirlenmesi**

```python
# -*- coding: utf-8 -*-
"""Mekanizma: ozellik kumesi kirlenmesi."""
import re, statistics
from collections import Counter
TOPF=150
AR_DIAC=re.compile(r'[ً-ْٰـٓ-ٟۖ-ۭ]')
def norm(s):
    s=AR_DIAC.sub('',s or '').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ى','ي')
    return re.sub(r'\s+',' ',re.sub(r'[^ء-ي\s]',' ',s)).strip()
def tanzil(y):
    ws=[]
    for s in open(y,encoding="utf-8"):
        p=s.rstrip("\n").split("|")
        if len(p)>=3 and p[0].isdigit(): ws+=norm(p[2]).split()
    return ws
Q=tanzil("tz-uthmani.txt")
TAM=[w for s in open("bukhari_tam.txt",encoding="utf-8") for w in s.split()]
MAT=[w for s in open("bukhari_matn.txt",encoding="utf-8") for w in s.split()]
cq=Counter(Q); nq=len(Q)

for ad, B in [("tam metin", TAM), ("yalniz matn", MAT)]:
    feats=[w for w,_ in Counter(Q+B).most_common(TOPF)]
    yok=[f for f in feats if cq[f]==0]
    nadir=[f for f in feats if 0<cq[f]/nq*1000<0.1]
    kapsam=sum(cq[f] for f in feats)/nq
    print(f"\n=== ozellik kumesi: Kur'an + Buhari({ad}) ===")
    print(f"  Kur'an'da HIC gecmeyen ozellik : {len(yok)} / {TOPF}")
    print(f"  Kur'an'da binde 0.1'den seyrek : {len(nadir)} / {TOPF}")
    print(f"  ozelliklerin Kur'an metnini kaplama orani: %{kapsam*100:.1f}")
    if yok: print("  ornekler:", " · ".join(yok[:8]))
```

### Çıktı (2026-08-28)

```
=== I-80 YENIDEN URETIM · 2026-08-28T18:54Z ===

Kuran (Tanzil Uthmani)        77,881 jeton
Kuran (Tanzil Simple)         78,248 jeton
Buhari (tam metin)           517,131 jeton
Buhari (yalniz matn)         371,542 jeton

### 1 · KORPUS ICI DAGILIM (ayni dil, ayni ozellik kumesi)

  Kuran (Tanzil Uthmani)   0.764   (31 blok)
  Buhari (tam metin)       1.051   (206 blok)
     oran 0.727  ->  Kur'an %27 daha homojen

  Kuran (Tanzil Uthmani)   0.956   (31 blok)
  Buhari (yalniz matn)     1.031   (148 blok)
     oran 0.927  ->  Kur'an %7 daha homojen

  Kuran (Tanzil Simple)    0.815   (31 blok)
  Buhari (tam metin)       1.051   (206 blok)
     oran 0.775  ->  Kur'an %22 daha homojen

### 2 · BOYUT KONTROLU (Buhari, Kur'an buyuklugune indirgenmis)

  Buhari (tam metin)
     Kur'an: 77,881 jeton -> 31 blok | karsi korpus 517,131 jeton
     Kur'an ic dagilim        : 0.764
     ayni buyuklukte dilim x200: ort 1.096  sd 0.007  %95 [1.081, 1.106]
     z = -46.8   p = 0.0050   altinda mi: EVET

  Buhari (yalniz matn)
     Kur'an: 77,881 jeton -> 31 blok | karsi korpus 371,542 jeton
     Kur'an ic dagilim        : 0.956
     ayni buyuklukte dilim x200: ort 1.081  sd 0.009  %95 [1.064, 1.093]
     z = -14.3   p = 0.0050   altinda mi: EVET


tam metin  : 517,131 jeton
isnad      : 143,952 jeton  (%28)
matn       : 371,542 jeton  (%72)

### isnad tek basina ne kadar dagilimli (kendi ozellik kumesinde)
  isnad  1.102   (57 blok)
  matn   1.030   (148 blok)
  tam    1.053   (206 blok)

### DENETIM: ayni korpusun iki yarisi (olcut saglamligi)
  matn ilk yari  : 1.046
  matn ikinci yari: 1.053


=== ozellik kumesi: Kur'an + Buhari(tam metin) ===
  Kur'an'da HIC gecmeyen ozellik : 33 / 150
  Kur'an'da binde 0.1'den seyrek : 21 / 150
  ozelliklerin Kur'an metnini kaplama orani: %33.2
  ornekler: بن · حدثنا · ابو · يا · حدثني · اخبرنا · عمر · سعيد

=== ozellik kumesi: Kur'an + Buhari(yalniz matn) ===
  Kur'an'da HIC gecmeyen ozellik : 10 / 150
  Kur'an'da binde 0.1'den seyrek : 16 / 150
  ozelliklerin Kur'an metnini kaplama orani: %36.7
  ornekler: بن · يا · ابو · عمر · عائشة · شيئا · الصلاة · الرجل
```
