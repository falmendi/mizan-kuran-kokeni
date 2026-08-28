# -*- coding: utf-8 -*-
"""portal_enjekte.py · uretilen bloklari portal.html'e basar (K-123).

NEDEN ARSIVDE: bu betik K-118'den beri kullaniliyordu ama OTURUM
KONTEYNERINDE duruyordu, arsivde degil. Yani `kaynak_uret.py` HTML'i
uretiyor, ama onu portalin NERESINE koyacagini bilen sey arsivin disindaydi.
Konteyner silinince uretim zinciri kopardi. Faik'in sorusu bunu ortaya
cikardi: "bu yayin index.html'i kim generate ediyor?"

ZINCIR:
  kalemler.py + kaynak_haritasi.py  ->  kaynak_uret.py  ->  BU BETIK  ->  portal.html
                                                                             |
                                                     senkronda birebir kopya v
                                                                       yayin/index.html

NOT: hedef blok dizinin SON ogesi oldugunda kapanis `}, degil `} olur;
ikisi de yakalanir (ilk denemede bu yuzden hicbir blok bulunamadi).

Kullanim:  python3 portal_enjekte.py [--kontrol]
  --kontrol : hicbir sey yazmaz, yalnizca portaldaki blok ile uretilenin
              ayni olup olmadigini soyler (denetim turu 12 bunu kullanir).
"""
import re, io, os, sys, importlib.util

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _bul(ad, ek=("", "dokumanlar", "betikler", "portal", "yayin-ust", "denetim", "yayin")):
    for d in ek:
        y = os.path.join(KOK, d, ad) if d else os.path.join(KOK, ad)
        if os.path.exists(y):
            return y
    return None

def _yukle(ad):
    y = _bul(ad)
    if not y:
        raise FileNotFoundError(ad)
    d = os.path.dirname(y)
    if d not in sys.path:
        sys.path.insert(0, d)
    sp = importlib.util.spec_from_file_location(ad[:-3], y)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m

BLOK = re.compile(
    r'(\{b:"Bu bölümü besleyen okumalar", id:"kaynaklar", et:")(\d+)( okuma", g:`\n)(.*?)(`\},?)',
    re.S)
BASLIK = re.compile(r'^S\.(b\d+\w*)\s*=\s*\{', re.M)

# K-127: isaretli genel blok — bolum sayfalarina bagli olmayan uretilen
# icerik icin. Bolum bloklari S.b<n> icinde arandigi icin S.hesap gibi
# sayfalar o yoldan enjekte edilemiyordu; bu kalip sayfadan bagimsiz.
ISARET = "<!-- URETILEN: %s -->"
ISARET_SON = "<!-- /URETILEN -->"


def isaretli_blok(t, ad, icerik):
    """t icindeki <!-- URETILEN: ad --> ... <!-- /URETILEN --> arasini degistirir.
    (yeni_metin, eski_icerik) doner; isaret yoksa (t, None)."""
    bas = ISARET % ad
    i = t.find(bas)
    if i < 0:
        return t, None
    i += len(bas)
    j = t.find(ISARET_SON, i)
    if j < 0:
        return t, None
    return t[:i] + "\n" + icerik + "\n" + t[j:], t[i:j]


def isle(yaz=True):
    """Butun bolumleri uretir. yaz=False ise yalniz FARK raporu doner."""
    ku = _yukle("kaynak_uret.py")
    yol = _bul("portal.html")
    if not yol:
        raise FileNotFoundError("portal.html")
    t = io.open(yol, encoding="utf-8").read()
    bas = [(m.start(), m.group(1)) for m in BASLIK.finditer(t)]
    bas.append((len(t), None))

    parcalar, rapor, fark = [], [], []
    for (i, bo), (j, _) in zip(bas, bas[1:]):
        if bo is None:
            break
        parca = t[i:j]
        num = bo[1:]
        blok = ku.portal_blok(num)
        m = BLOK.search(parca)
        if blok is None or not m:
            continue
        n = len(ku.bolum_kaynaklari().get(num, []))
        eski_n, eski_blok = int(m.group(2)), m.group(4)
        # NOT: enjeksiyon blogu `blok + "\n"` olarak yaziyor; karsilastirma
        # bunu hesaba katmazsa her kosuda 1 karakterlik SAHTE fark cikar
        # (ilk kontrol turunda sekiz blogun sekizi de oyle raporlandi).
        if eski_n != n or eski_blok != blok + "\n":
            fark.append((bo, eski_n, n, len(eski_blok), len(blok)))
        yeni = (parca[:m.start()] + m.group(1) + str(n) + m.group(3)
                + blok + "\n" + m.group(5) + parca[m.end():])
        parcalar.append((i, j, yeni))
        rapor.append((bo, eski_n, n, len(eski_blok), len(blok)))

    # --- isaretli bloklar (K-127) ---
    for ad, uretici in (("hesap-ornek", "hesap_ornek"),):
        icerik = getattr(ku, uretici)()
        yeni_t, eski = isaretli_blok(t, ad, icerik)
        if eski is None:
            continue
        if eski.strip() != icerik.strip():
            fark.append((ad, "-", "-", len(eski.strip()), len(icerik.strip())))
        rapor.append((ad, "-", "-", len(eski.strip()), len(icerik.strip())))
        t = yeni_t

    if yaz:
        for i, j, yeni in reversed(parcalar):
            t = t[:i] + yeni + t[j:]
        io.open(yol, "w", encoding="utf-8").write(t)
    return rapor, fark


if __name__ == "__main__":
    kontrol = "--kontrol" in sys.argv
    rapor, fark = isle(yaz=not kontrol)
    if kontrol:
        print("### PORTAL BLOK TUTARLILIGI (uretilen ↔ portaldaki)\n")
        print("  uretilen blok : %d" % len(rapor))
        if fark:
            print("\n  ⚠ SAPAN BLOK: %d" % len(fark))
            for bo, e, n, eu, yu in fark:
                print("     %-6s okuma %s→%s   karakter %s→%s" % (bo, e, n, eu, yu))
            print("\n  (portal_enjekte.py calistirilmali)")
        else:
            print("  (temiz)")
    else:
        print(f"{'bölüm':<7}{'okuma':>12}{'karakter':>20}")
        for bo, e, n, eu, yu in rapor:
            ok = f"{e} → {n}" if e != n else f"{n}"
            ka = f"{eu:,} → {yu:,}" if eu != yu else f"{yu:,}"
            print(f"{bo:<7}{ok:>12}{ka:>20}{'  ←' if e != n else ''}")
        print(f"\n{len(rapor)} blok yeniden üretildi")
