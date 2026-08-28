# -*- coding: utf-8 -*-
"""yayin/index.html'i URETIR: belge kabugu + portal govdesi (K-129).

NEDEN VAR: portal.html bir ARTIFACT GOVDESI olarak yazildi — <!DOCTYPE> yok,
<html> yok, <head> yok, hicbir <meta> yok. Artifact platformu bunlari
sarmalayarak ekliyordu. K-075 portali oldugu gibi yayin/index.html yapti ve
GitHub Pages'te sarmalayan kimse yok.

SONUCU OLCULDU (dort cihazda birden): viewport meta olmadigi icin telefon
sayfayi 980 px genisliginde kurup kucultuyor, ve @media (max-width:...)
kurallarinin HICBIRI calismiyor. Yani K-112'nin pil kaydirmasi, K-126'nin
uyari kutusu duzeltmesi, K-127'nin tek-sutun izgarasi — mobil icin yazilan
her sey olu koddu.

AYRIM: portal.html KANONIK GOVDEDIR ve elle duzenlenir; yayin/index.html
URETILIR ve elle duzenlenmez. Ayna turu (4) artik md5 degil GOVDE
karsilastirmasi yapar.

Kullanim: python3 yayin_index_uret.py [--kontrol]
"""
import io, os, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL = os.path.join(KOK, "portal", "portal.html")
HEDEF  = os.path.join(KOK, "yayin", "index.html")

AYRAC = "</style>"

BASLIK = """<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="description" content="Kur'an'ın kökenine dair altı kanıt kümesinin ön-kayıtlı, karar-defterli ve bağımsız denetimden geçmiş Bayesçi tartımı. Nihai bir yüzde ilan edilmez; önsel okuyucunundur.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
"""

ORTA = """</head>
<body>
"""

SON = """
</body>
</html>
"""


def uret():
    p = io.open(PORTAL, encoding="utf-8").read()
    i = p.find(AYRAC)
    if i < 0:
        raise SystemExit("portal.html icinde </style> bulunamadi — yapi degismis")
    i += len(AYRAC)
    kafa, govde = p[:i], p[i:]
    return BASLIK + kafa + ORTA + govde.lstrip("\n") + SON


def govde_al(t):
    """Uretilmis index.html'den portal govdesini geri cikarir (ayna turu icin)."""
    a = t.find("<title>")
    b = t.rfind(SON.strip())
    if a < 0 or b < 0:
        return None
    return t[a:b].replace(ORTA, "\n", 1)


if __name__ == "__main__":
    yeni = uret()
    if "--kontrol" in sys.argv:
        eski = io.open(HEDEF, encoding="utf-8").read() if os.path.exists(HEDEF) else ""
        print("### YAYIN INDEX TUTARLILIGI\n")
        print("  (temiz)" if eski == yeni else
              "  ⚠ SAPMA: yayin/index.html uretilenden farkli (%d → %d karakter)"
              % (len(eski), len(yeni)))
    else:
        io.open(HEDEF, "w", encoding="utf-8").write(yeni)
        print("yayin/index.html uretildi: %d karakter (portal %d)"
              % (len(yeni), len(io.open(PORTAL, encoding="utf-8").read())))
