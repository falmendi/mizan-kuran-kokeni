# -*- coding: utf-8 -*-
"""08-ON model durumu: konsolide kalem tablosu + bant on-kaydi + duyarlilik."""
from bayes_protokol import kume_L, bf_eff, basabas_onsel, b_yildiz, grup_L, RHO, CAP_KUME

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
# K-020: kendi kalem kopyasi KALDIRILDI. Kanonik tablo kalemler.py'de.
# Bantlar orada tanimli oldugu icin bant() fonksiyonu artik yalnizca
# tarihsel referans; KALEMLER kanonikten turetilir.
from kalemler import M as _M
KALEMLER = {k: [(ad, L, "-", bant, False) for ad, L, bant, _s in v] for k, v in _M.items()}
def bant(L, derece=None, kayitli=None, sifira_zorla=False):
    return tuple(kayitli) if kayitli else (L, L)

def kume_listesi(uc=None, rho=RHO):
    """uc=None orta; uc='H6' en pozitif (askin kaynak); uc='dogal' en negatif. (K-013 etiket duzeltmesi)"""
    out={}
    for k, items in KALEMLER.items():
        v=[]
        for ad,L,d,kb,z in items:
            lo,hi = kb
            v.append((ad, hi if uc=="H6" else lo if uc=="dogal" else L))
        out[k]=v
    return out

def _kume_L(items, rho):
    # K-061: tek uygulama — esitlikte ortalama (bayes_protokol.grup_L)
    return max(-CAP_KUME, min(CAP_KUME, grup_L([L for _,L in items], rho)))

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
    calistir("H6","DUSMANCA -> H6 lehine (askin kaynak ucu)")
    calistir("dogal","DUSMANCA -> dogal model ucu (simetri icin)")
    print("\n### RHO DUYARLILIGI (korelasyon indirimi — 01b seffaflik notu)")
    for r in (0.0,0.15,0.3,0.5,1.0):
        calistir(None,f"  rho={r:.2f}",rho=r)
    print("\n### TORNADO (orta, rho=0.3)")
    d=kume_listesi(None)
    for k in list(d):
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
    """Her kalem ayni oranda (b) kendi H6-ucuna cekilirse: isaret hangi b'de doner? (K-013 etiket duzeltmesi: pozitif uc = H6)"""
    B=_bantli()
    print("\n### SISTEMATIK EGILIM — TEK ortak sapma katsayisi b, TUM kalemlere ayni anda")
    n=sum(len(v) for v in KALEMLER.values());print(f"  b=0 orta tahmin, b=1 her kalem H6-ucunda ({n} kalemin hepsi ayni yonde hatali)")
    def L_at(b):
        d={k:[(ad, L + b*(hi-L)) for ad,L,lo,hi in v] for k,v in B.items()}
        return toplam_from(d)
    for b in [i/10 for i in range(0,11)]:
        print(f"  b={b:.2f}  L={L_at(b):+.3f}  basabas onsel={basabas_onsel(bf_eff(L_at(b)))*100:5.1f}%")
    esik,t=b_yildiz(L_at)          # K-021: sentez_hesap ile ORTAK cozucu
    onc=L_at(esik-0.001)
    print(f"  --> ISARET DONME ESIGI: b* = {esik:.3f}  "
          f"(her katsayida bandinin ~%{esik*100:.0f}'i kadar SISTEMATIK H6-yonlu sapma gerekiyor)")
    print(f"      UYARI: esikte L {onc:+.3f} -> {t:+.3f} SICRIYOR (sicrama {t-onc:+.3f}). "
          f"Sifiri gecmiyor, atliyor — 'mevcut' kural sureksiz (K-013). Bkz. I-19.")

def kume_bazli():
    print("\n### KUME BAZLI DUSMANCA — sadece TEK kume H6-ucuna cekiliyor, digerleri orta")
    B=_bantli()
    for hedef in B:
        d={k:[(ad, hi if k==hedef else L) for ad,L,lo,hi in v] for k,v in B.items()}
        t=toplam_from(d)
        print(f"  {hedef:30s} L={t:+.3f}  {'ISARET DONER' if t>0 else 'isaret korunur'}"
              f"  basabas onsel={basabas_onsel(bf_eff(t))*100:5.1f}%")

mc(); sistematik(); kume_bazli()
