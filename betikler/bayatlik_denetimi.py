# -*- coding: utf-8 -*-
"""BAYATLIK DENETIMI — kanonik degerleri betikten al, butun canli yuzeyleri tara."""
import io,os,re,sys,subprocess,glob,unicodedata

# K-108: yuzeyler DOSYA ADIYLA listelenir, dizinle degil.
# Sabit "denetim/" onekiyle listeleniyorlardi; bulutta dogru, CIHAZDA yoktu
# (cihazda dokumanlar/ + betikler/ + kok). Betik cihazda kostugunda dokuz
# yuzeyi "YOK" diye atliyor ve KISMI bir tarama yapip TEMIZ diyordu.
CANLI_ADLAR = ["08-ON-model-durumu.md","08-10-sentez.md","03-05-11-icerik-paralelligi.md",
 "04b-dilsel-yapi.md","06-07-biyografik-imkanlar.md","09-bilimsel-temalar-embriyoloji.md",
 "11-simetri-kontrolu-sentez.md","00-ARSIV-YAPISI-VE-SENKRONIZASYON.md",
 "12b-kaynakca-ve-dogrulanmamis-kaynaklar.md","12d-okuma-kaydi.md","13-okur-surumu.md",
 "DEVIR-NOTU.md","portal.html","README.md","DURUM.md",
 "HARITA.md","CITATION.cff",".zenodo.json"]

# ESKI (artik yanlis) degerler -> ne olmali
ESKI = {
 r"0[.,]795":"0.810", r"0[.,]760":"0.775", r"0[.,]865":"0.915", r"1[.,]250":"1.300",
 r"%\s?85[.,]2":"%85,6", r"%\s?86[.,]2":"%86,6", r"%\s?88[.,]0":"%89,2", r"%\s?94[.,]7":"%95,2",
 r"0[.,]365":"0.380 (06/07 kumesi)", r"\+0[.,]105":"+0.055 (ikincil kirilganlik)",
 r"≈%1,8|%1,83":"%1,6 / %1,63", r"b\*\s*≈\s*0[.,]28":"b* ~0.30",
 r"21 tam \+ 4 kismen|21 tam \+ 4 kısmen":"16 tam + 3 kismen",
 r"20 tam \+ 4 kismen|20 tam \+ 4 kısmen":"16 tam + 3 kismen",
 r"\+0[.,]185/\+0[.,]080":"+0.170/+0.065 (03/05/11 dusmanca)",
}
# K-108: kok dizin betigin KENDI yerinden turetilir; sabit yol yoktu diye
# betik yalnizca bulut kopyasinda kosuyordu ve bagimsiz uretilemiyordu.
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(KOK)
print("# kok:", KOK)

# K-108: arama SIRALI, yoksa aynanin kopyasi calisma kopyasini golgeleyebilir.
# "yayin/" kasten disarida: o bir AYNA, canli yuzey degil; §4'te ayrica denetlenir.
ARAMA_SIRASI = [".", "dokumanlar", "betikler", "portal", "yayin-ust", "denetim",
                # SON CARE: yalnizca ayna agacinda bulunan dosyalar (CITATION.cff,
                # .zenodo.json). §4 aynayi zaten dogruladigi icin guvenli.
                "yayin"]

def _bul(ad):
    """Kanonik yerlerde SIRAYLA ara. Ayna agaclari (yayin/, _emekli/) haric."""
    for d in ARAMA_SIRASI:
        y = os.path.join(d, ad) if d != "." else ad
        if os.path.isfile(y):
            return os.path.normpath(y)
    return None

CANLI, EKSIK = [], []
for _ad in CANLI_ADLAR:
    _y = _bul(_ad)
    (CANLI if _y else EKSIK).append(_y or _ad)
if EKSIK:
    print("  ⚠ ARSIVDE BULUNAMADI (%d): %s" % (len(EKSIK), ", ".join(EKSIK)))
print("  taranan yuzey: %d/%d\n" % (len(CANLI), len(CANLI_ADLAR)))
print("### 1 · ESKI SAYI TARAMASI (canli yuzeyler)\n")
bulundu=0
for f in CANLI:
    if not os.path.exists(f): print("  YOK:",f); continue
    s=io.open(f,encoding="utf-8").read()
    hits=[]
    for pat,dogru in ESKI.items():
        for m in re.finditer(pat,s):
            a=max(0,m.start()-70); b=min(len(s),m.end()+50)
            ctx=s[a:b].replace("\n"," ")
            hits.append((m.group(0),dogru,ctx))
    if hits:
        print("── %s (%d)"%(f,len(hits)))
        for g,d,c in hits[:12]:
            print("    [%s → %s] …%s…"%(g,d,c))
        bulundu+=len(hits)
print("\nTOPLAM SUPHELI: %d\n"%bulundu)

# ---------------------------------------------------------------------------
# 2 · BASLIK IDDIASI TARAMASI  (K-108)
#
# K-107 bu tarama olmadan yapildi ve bir kalemi kacirdi:
# 11-simetri-kontrolu-sentez.md "## 5 · GUNCEL MODEL DURUMU" basligi
# K-012 turunun sayilarini tasiyordu. Dosyada BASKA bir bolumde (§4)
# tarihsel isaret vardi; triyaj "dosyada isaret var" diye gecti,
# isaretin KAPSAMI §5'i ortmuyordu.
#
# Kural: guncellik IDDIA eden bir baslik, altinda kanonik olmayan bir
# kume-disi toplam tasiyorsa, ISARETI kendi bolumunde olmak zorundadir.
# ---------------------------------------------------------------------------
IDDIA = re.compile(r"^#{2,4}[^\n]*(?:[Gg][üuÜU][Nn][Cc][Ee][Ll]|MEVCUT DURUM|SON DURUM)[^\n]*$", re.M)
# bolum govdesinde aranan: kume-disi toplam / basabas onsel imzasi
TOPLAM_IZI = re.compile(r"(TOPLAM|toplam)\s*\|?\s*\*{0,2}[−-]?\d|başabaş önsel\s*\*{0,2}%")
# bolumun kendi icinde tarihsel isaret var mi?
ISARET = re.compile(r"K-1\d\d işareti|TARİHSEL|tarihsel|kendi dönemine|o turun|yeniden üretildi|güncel değil")

print("### 2 · BASLIK IDDIASI TARAMASI (K-108)\n")
supheli=0
for f in CANLI:
    if not os.path.exists(f): continue
    s=io.open(f,encoding="utf-8").read()
    basliklar=list(IDDIA.finditer(s))
    for i,m in enumerate(basliklar):
        son = basliklar[i+1].start() if i+1<len(basliklar) else len(s)
        # bolum govdesi: bu bashktan sonraki ilk ayni/ust seviye basliga kadar
        sonraki = re.search(r"^#{1,4} ", s[m.end():son], re.M)
        govde = s[m.end(): m.end()+ (sonraki.start() if sonraki else min(4000, son-m.end()))]
        if TOPLAM_IZI.search(govde):
            kapsamda = bool(ISARET.search(m.group(0)) or ISARET.search(govde[:900]))
            if not kapsamda:
                print("  ⚠ %s :: %s" % (f, m.group(0).strip()[:90]))
                supheli+=1
print("  (temiz)" if supheli==0 else "", "\nBASLIK IDDIASI SUPHELI: %d\n"%supheli)

# ---------------------------------------------------------------------------
# 3 · PORTAL SAYI KARTI TARAMASI  (K-108)
#
# K-107 portali "70 sayisal yeri hatasiz" diye temiz ilan etti. Degildi.
# Sebep: tarama DUZ METIN oruntusu ariyordu ("21 tam + 4 kismen"), ama portal
# ayni bilgiyi JS DIZISI olarak tutuyor: ["21","katsayiya degen acik kunye"].
# Ayni sayfada govde metni "16 tam ve 3 kismen" diyordu -> sayfa kendi kendisiyle
# celisiyordu. Ayrica b06 kartinda K-100'un tasidigi Stein katsayisi hala +0.10 idi.
#
# Bu tur artik kartlari KANONIK degerlerle dogrudan karsilastirir.
# ---------------------------------------------------------------------------
print("### 3 · PORTAL SAYI KARTI TARAMASI (K-108)\n")
PORTAL = "portal/portal.html"
KANON = {   # kart etiketinde gecen anahtar  ->  olmasi gereken deger
 "en iyimser kural":"−0.775", "en kötümser kural":"−1.300",
 "alt sınır":"%85,6", "işaretin dönme olasılığı":"≈%1,6",
 "katsayıya değen açık künye":"16", "kısmen kapanmış":"3",
 "tam okunan makale":"39",
 "okuryazarlık zemini kalemi":"+0.05",
 "kanıt kalemi":"34", "oynayabilen kalem":"25",
}
if os.path.exists(PORTAL):
    h = io.open(PORTAL, encoding="utf-8").read()
    kartlar = dict((b, a) for a, b in re.findall(r'\["([^"]*)","([^"]*)"', h))
    kotu = 0
    for etiket, dogru in KANON.items():
        bulunan = [v for k, v in kartlar.items() if etiket in k]
        if not bulunan:
            print("  ? kart bulunamadi: %s" % etiket); continue
        if bulunan[0] != dogru:
            print("  ⚠ %-32s kart=%-9s kanonik=%s" % (etiket, bulunan[0], dogru)); kotu += 1
    print("  (temiz)" if kotu == 0 else "", "\nPORTAL KARTI SUPHELI: %d\n" % kotu)
else:
    print("  portal bulunamadi\n")

# ---------------------------------------------------------------------------
# 4 · AYNA TUTARLILIGI  (K-108)
#
# Arsiv birden fazla agacta duruyor (00-ARSIV-YAPISI §1: "ucu kolayca ayrisiyor").
# K-108'de dorduncu bir agac KAZAYLA olustu: senkron tar'i "denetim/" onekiyle
# paketlendi, cihazin duzeni ise dokumanlar/+betikler/+kok. Dosyalar yanlis yere
# indi, md5 dogrulamasi GECTI (yeni yazilan kopya kendisiyle karsilastirildi)
# ve gercek arsiv bir tur boyunca K-107'de kaldi.
#
# Ders: "dogru yazildi mi" ile "dogru YERE yazildi mi" ayri sorulardir.
# ---------------------------------------------------------------------------
print("### 4 · AYNA TUTARLILIGI (K-108)\n")
import hashlib
def _md5(y):
    return hashlib.md5(io.open(y,"rb").read()).hexdigest()

AYNA = [("yayin/dokumanlar", "dokumanlar"), ("yayin/betikler", "betikler")]
# K-129: yayin/index.html ARTIK BIREBIR KOPYA DEGIL — belge kabugu (doctype,
# <head>, viewport meta, favicon) eklenerek URETILIYOR. Sebep: portal.html bir
# artifact govdesidir ve Pages'te onu sarmalayan kimse yok; viewport meta
# olmadigi icin telefon sayfayi 980 px kurup kucultuyordu ve butun @media
# kurallari olu koddu. Karsilastirma md5 degil GOVDE duzeyinde yapilir.
AYNA_TEK = [("yayin/README.md","yayin-ust/README.md"),
            ("yayin/DURUM.md","yayin-ust/DURUM.md"),
            ("yayin/HARITA.md","yayin-ust/HARITA.md"),
            ("HARITA.md","yayin-ust/HARITA.md")]
fark = 0; bakildi = 0
for ayna_d, kok_d in AYNA:
    if not os.path.isdir(ayna_d) or not os.path.isdir(kok_d): continue
    for ad in sorted(os.listdir(ayna_d)):
        a, k = os.path.join(ayna_d, ad), os.path.join(kok_d, ad)
        if not (os.path.isfile(a) and os.path.isfile(k)): continue
        bakildi += 1
        if _md5(a) != _md5(k):
            print("  ⚠ AYRISMIS  %s  !=  %s" % (a, k)); fark += 1
for a, k in AYNA_TEK:
    if os.path.isfile(a) and os.path.isfile(k):
        bakildi += 1
        if _md5(a) != _md5(k):
            print("  ⚠ AYRISMIS  %s  !=  %s" % (a, k)); fark += 1
# Beklenmedik golge agac — YALNIZ cihaz duzeninde anlamli
# (bulut kok dizini bir ev dizinidir; oradaki dizinler arsivin isi degil).
if os.path.isdir("dokumanlar") and os.path.isdir("yayin"):
    # _to_delete: silme izni reddedildiginde kullanilan belgelenmis geri cekilme
    # yolu (K-126). Golge agac DEGIL — icerigi bilerek oraya tasinmis olur ve
    # kullanici tarafindan silinir. Listeye alinmasaydi tur her kosuda bagirirdi.
    # K-129: yayin/index.html govde karsilastirmasi
    try:
        _yi = os.path.join(KOK, "yayin", "index.html")
        _pp = os.path.join(KOK, "portal", "portal.html")
        if os.path.exists(_yi) and os.path.exists(_pp):
            bakildi += 1
            sys.path.insert(0, os.path.join(KOK, "betikler"))
            import yayin_index_uret as _yiu
            _beklenen = _yiu.uret()
            _mevcut = io.open(_yi, encoding="utf-8").read()
            if _mevcut != _beklenen:
                print("  ⚠ AYRISMIS  yayin/index.html  (yayin_index_uret.py calistirilmali)")
                fark += 1
    except Exception as _e:
        print("  ? yayin/index.html turu kosulamadi: %s" % _e)

    BILINEN = ("dokumanlar","betikler","portal","sonuclar","yayin","yayin-ust",
               "temin","_emekli","_to_delete","__pycache__")
    for d in sorted(os.listdir(".")):
        if os.path.isdir(d) and not d.startswith(".") and d not in BILINEN:
            print("  ⚠ GOLGE AGAC OLABILIR: %s/  (senkron yanlis yere inmis olabilir)" % d)
            fark += 1
print(("  (temiz — %d dosya)" % bakildi) if fark == 0 else "",
      "\nAYNA AYRISMASI: %d\n" % fark)

# ---------------------------------------------------------------------------
# 5 · PORTAL METIN ICI SAYI TARAMASI  (K-108)
#
# §3 kartlari veri yapisi olarak denetliyor. Ama portal ayni sayilari
# GOVDE METNI icinde de tasiyor ve orada duz metin taramasi da gormuyor,
# cunku sayi bicimi farkli ("73 kayit", "K-001…K-073", "6:1 – 18:1").
# Uc bayatlik boyle bulundu: yayindaki surumu BASTAN SONA okuyunca.
# Ders: bir yuzeyin BUTUN bicimlerini tanimadan "temiz" denemez.
# ---------------------------------------------------------------------------
print("### 5 · PORTAL METIN ICI SAYI TARAMASI (K-108)\n")
if os.path.exists(PORTAL):
    h = io.open(PORTAL, encoding="utf-8").read()
    # K-125: sabit yazilmaz, KARAR DEFTERINDEN turetilir. Onceki hali
    # "KARAR = 124" diye sabitti; K-125 defteri 125'e cikarinca kontrol
    # portali dogru, KENDISINI bayat hale getirdi ve uc yanlis pozitif
    # uretti. K-109'un dersi ("kalibrasyon eksen etiketlerinden turetilir,
    # sabit sayi yazilmaz") sayi sayaclarina da uygulanir.
    _DOK = len([f for f in os.listdir(os.path.join(KOK, "dokumanlar")) if f.endswith(".md")])
    _BET = len([f for f in os.listdir(os.path.join(KOK, "betikler")) if f.endswith(".py")])
    _kk = os.path.join(KOK, "dokumanlar", "12-arsiv-karar-kaydi.md")
    KARAR = len(set(re.findall(r"^#{2,4} (K-\d+)", io.open(_kk, encoding="utf-8").read(), re.M)))
    kotu = 0
    kontroller = [
        (r"defterde (\d+) kayıt", str(KARAR), "karar defteri sayaci (govde)"),
        (r'et:"(\d+) kayıt"', str(KARAR), "karar defteri sayaci (baslik)"),
        (r"K-001…K-(\d+)", "%03d" % KARAR, "karar numarasi araligi (sozluk)"),
        (r"(\d+) kararlık", str(KARAR), "ayak bilgisi"),
        (r"(\d+) karar", str(KARAR), "genel karar sayaci"),
        (r"lehine 6:1 – (\d+):1", "20", "oran rozeti (10^1.300 = 19,95)"),
        # K-128: footer sayimlari. "31 dokuman, 22 betik" yaziyordu; gercek
        # 32 ve 30 idi. Hicbir tur bunlara bakmiyordu — turler karar
        # sayacini, oran rozetini ve kalem sayilarini tariyordu, ama
        # arsivin KENDI BUYUKLUGUNU beyan eden satiri hic kimse. Sayilar
        # dosya sisteminden turetiliyor, sabit yazilmiyor (K-109/K-125).
        (r"Kaynak arşiv: (\d+) doküman", str(_DOK), "footer dokuman sayaci"),
        (r"doküman, (\d+) betik", str(_BET), "footer betik sayaci"),
        # K-116: sayinin YEDINCI yasama bicimi — HARFLE yazilmis hali.
        # K-114 aday sayisini 8->10 yapti; "0 / 10" karti ve kisaca guncellendi
        # ama iki yerde "Sekiz adayin" / "Sekiz adaydan" yaziyla kalmisti ve
        # rakam arayan hicbir tarama bunu goremezdi.
        (r"(\w+) aday(?:ın|dan|ın hiçbirinde)", "On", "aday sayaci (harfle yazilmis)"),
    ]
    for pat, dogru, ad in kontroller:
        bulunanlar = set(re.findall(pat, h))
        for b in bulunanlar:
            if b != dogru:
                print("  ⚠ %-34s bulunan=%-6s olmasi gereken=%s" % (ad, b, dogru)); kotu += 1
    print("  (temiz)" if kotu == 0 else "", "\nPORTAL METIN SUPHELI: %d\n" % kotu)

# ---------------------------------------------------------------------------
# 6 · PORTAL EKSEN GEOMETRISI  (K-109)
#
# Faik ana sayfadaki sayi dogrusunu isaret edip "bu gosterge ne ifade ediyor"
# diye sordu. Cevap: dogru sey, ama YANLIS YERDE. Dort noktanin cx degerleri
# K-100 oncesi konumlardaydi (-1.250 / -0.865 / -0.795 / -0.760); ipuclari
# yeni degerleri soyluyordu. Resim eski sayilari gosteriyordu.
#
# Bu, sayinin ALTINCI yasama bicimi: PIKSEL GEOMETRISI. Ne duz metin (§1),
# ne veri yapisi (§3), ne govde metni (§5) taramasi gorebilirdi — sayi
# 'cx="105"' olarak yaziliydi.
#
# Kalibrasyon eksen etiketlerinden turetilir; sabit sayi yazilmaz.
# ---------------------------------------------------------------------------
print("### 6 · PORTAL EKSEN GEOMETRISI (K-109)\n")
if os.path.exists(PORTAL):
    h = io.open(PORTAL, encoding="utf-8").read()
    i = h.find('class="eksen"')
    seg = h[i:i + 2600] if i >= 0 else ""
    etk = re.findall(r'<text x="([\d.]+)" y="104"[^>]*>(−?[\d.]+)</text>', seg)
    kotu = 0
    if len(etk) < 2:
        print("  ? eksen etiketleri okunamadi"); kotu += 1
    else:
        xs = [(float(a), float(b.replace("−", "-"))) for a, b in etk]
        (x1, L1), (x2, L2) = xs[0], xs[1]
        px = (x2 - x1) / (L2 - L1)
        x0 = x1 - L1 * px
        print("  kalibrasyon: %.1f px / 1 L · L=0 -> x=%.1f" % (px, x0))
        TOL = 1.0  # piksel
        for m in re.finditer(
                r'data-ipucu="([^"]*?)L = (−[\d.]+)[^"]*"><circle cx="([\d.]+)"', seg):
            ad = m.group(1).split("·")[0].strip()
            L = float(m.group(2).replace("−", "-"))
            cx = float(m.group(3))
            olmali = x0 + L * px
            if abs(cx - olmali) > TOL:
                print("  ⚠ %-22s ipucu L=%+.3f ama cx=%s  (o konum L=%+.3f)"
                      % (ad, L, cx, (cx - x0) / px)); kotu += 1
        r = re.search(r'<rect x="([\d.]+)"[^>]*width="([\d.]+)"', seg)
        if r:
            a, w = float(r.group(1)), float(r.group(2))
            bl, br = (a - x0) / px, (a + w - x0) / px
            if abs(bl - (-1.300)) > 0.005 or abs(br - (-0.775)) > 0.005:
                print("  ⚠ bant L=%+.3f..%+.3f  (olmasi gereken −1.300..−0.775)"
                      % (bl, br)); kotu += 1
    print("  (temiz)" if kotu == 0 else "", "\nEKSEN GEOMETRISI SUPHELI: %d\n" % kotu)

# ---------------------------------------------------------------------------
# 7 · K-015 UYGUNLUK TURU  (K-113)
#
# K-015: "bir kalem, birincil metni okunana kadar agirlik tasimaz."
# Bu kural bugune kadar BEYAN'di; sinanamiyordu, cunku "hangi okuma hangi
# kalemi tasiyor" hicbir yerde veri degildi. kaynak_haritasi.py o bagi
# kurdu; tur artik mekanik.
#
# Ilk kosuda 24 katsayi tasiyan kalemden 5'i acikta cikti; ucu ESLEME
# EKSIGIYDI, biri KAYDA GECMEMIS OKUMAYDI (86:7 tefsir hatti 09 dosyasinda
# iceriyiyle duruyordu ama 12d'de yoktu), BIRI GERCEK BOSLUK: "Recasting".
# ---------------------------------------------------------------------------
print("### 7 · K-015 UYGUNLUK TURU (K-113)\n")
try:
    import importlib.util as _ilu
    def _yukle(ad):
        y = _bul(ad)
        if not y: return None
        sp = _ilu.spec_from_file_location(ad[:-3], os.path.join(KOK, y))
        m = _ilu.module_from_spec(sp); sp.loader.exec_module(m); return m
    _kal = _yukle("kalemler.py"); _har = _yukle("kaynak_haritasi.py")
    if not (_kal and _har):
        print("  ? kalemler.py / kaynak_haritasi.py bulunamadi\n")
    else:
        _L = {ad: L for ks in _kal.M.values() for ad, L, _, _ in ks}
        _kume = {ad: k for k, ks in _kal.M.items() for ad, _, _, _ in ks}
        _okunan = set(x[2] for x in _har.OKUMA if x[2])
        _hayalet = sorted(_okunan - set(_L))          # haritada var, tabloda yok
        _tasiyan = [(a, l) for a, l in _L.items() if abs(l) > 1e-9]
        _acik = sorted([(a, l) for a, l in _tasiyan if a not in _okunan], key=lambda x: -abs(x[1]))
        print("  katsayi tasiyan kalem : %d" % len(_tasiyan))
        print("  arkasinda okuma olan  : %d" % (len(_tasiyan) - len(_acik)))
        for a in _hayalet:
            print("  ⚠ HARITADA OLUP TABLODA OLMAYAN KALEM: %s" % a)
        if _acik:
            print("\n  ⚠ ARKASINDA KAYITLI BIRINCIL OKUMA OLMAYAN KALEM: %d" % len(_acik))
            for a, l in _acik:
                print("     %+0.3f  %-46s [%s]" % (l, a, _kume[a]))
            print("     (bilinen ve kayitli: Recasting — I-75, K-113)")
        else:
            print("  (temiz)")
        print()
except Exception as _e:
    print("  ? tur kosulamadi: %s\n" % _e)


# ---------------------------------------------------------------------------
# 8 · HARITA ↔ OKUMA KAYDI TUTARLILIGI  (K-118, I-69)
#
# NEDEN: K-095 bir dosyanin okumasinin (03b) 12d'ye hic girmedigini buldu.
# K-117 bir bolum ailesinin (11) tamamini buldu. I-69 taramasi BES aile buldu:
# dort test korpusu, 11c'nin Yunanca/patristik tanıklari, 11d'nin donem
# taramasi, 11-EK/11b'nin kalani, 09'un `alaqa` sozluk hatti.
#
# Desen her seferinde ayni: OKUMA YAPILDI, SONUCU KULLANILDI, KAYDI DUSMEDI.
# Uc kez elle bulundu; dorduncusu icin elle bakmayi beklemek yontem degil.
#
# BU TUR: kaynak_haritasi.py MAKINE kaydi, 12d INSAN kaydi. Ikisi ayni seyi
# anlatmak zorunda. Haritadaki her kaynak 12d'de bulunabilmeli. Bulunamiyorsa
# ya kayit eksik ya harita yanlis; ikisi de kusur.
#
# SINIR (durustce): eslesme kaynak adindan cikarilan AYIRT EDICI bir jetona
# bakar. Jeton bulunamayan satir "eslesemedi" olarak degil, "atlandi" olarak
# raporlanir — sessiz gecmez.
# ---------------------------------------------------------------------------
print("### 8 · HARITA ↔ OKUMA KAYDI TUTARLILIGI (K-118)\n")

def _sadelestir(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    for a, b in [("ı","i"),("İ","I"),("ʾ",""),("ʿ",""),("’","'"),("‘","'"),
                 ("“",'"'),("”",'"'),("–","-"),("—","-")]:
        s = s.replace(a, b)
    return s.lower()

_ATLA_JETON = set("""the and for from with kitab kitabu risale bolum tamami
uzerine ilgili maddesi metin metni yazma kaynak analiz onsoz giris sonuc
konu birinci ikinci ucuncu dorduncu besinci""".split())

def _jeton(ad):
    """Kaynak adindan ayirt edici jetonlari cikarir (>=5 harf, sayi degil)."""
    t = _sadelestir(re.sub(r"[*`_\[\]()<>]", " ", ad))
    return [w for w in re.findall(r"[a-z']{5,}", t) if w not in _ATLA_JETON]

_y12d = _bul("12d-okuma-kaydi.md")
try:
    _har8 = _yukle("kaynak_haritasi.py")
except Exception:
    _har8 = None

if not _y12d or not _har8:
    print("  ? 12d ya da kaynak_haritasi.py bulunamadi\n")
else:
    _m12d = _sadelestir(open(os.path.join(KOK, _y12d), encoding="utf-8").read())
    _eksik, _atlanan = [], []
    for _kayit, _etiket in ((_har8.OKUMA, "OKUMA"), (_har8.ACIK, "ACIK")):
        for _r in _kayit:
            _ad = _r[0]
            _js = _jeton(_ad)
            if not _js:
                _atlanan.append((_etiket, _ad)); continue
            if not any(j in _m12d for j in _js):
                _eksik.append((_etiket, _ad, _js[:3]))
    print("  haritadaki kaynak satiri : %d" % (len(_har8.OKUMA) + len(_har8.ACIK)))
    print("  12d'de karsiligi bulunan : %d"
          % (len(_har8.OKUMA) + len(_har8.ACIK) - len(_eksik) - len(_atlanan)))
    if _atlanan:
        print("\n  · ayirt edici jeton uretilemedi (elle bakilmali): %d" % len(_atlanan))
        for _e, _a in _atlanan[:5]:
            print("     [%s] %s" % (_e, _a[:70]))
    if _eksik:
        print("\n  ⚠ HARITADA VAR, 12d'DE YOK: %d" % len(_eksik))
        for _e, _a, _j in _eksik:
            print("     [%s] %-58s  (arananlar: %s)" % (_e, _a[:58], ", ".join(_j)))
    else:
        print("  (temiz)")
    print()

# ---------------------------------------------------------------------------
# 9 · SIZAN ASISTAN CUMLESI  (K-118)
#
# NEDEN: I-69 taramasi 11d-donem-taramasi.md'nin 11. satirinda su cumleyi
# buldu: "I have the material I need. Writing up the findings." Turkce bir
# arsiv dokumaninin icinde, Ingilizce, ve YAYIN aynasinda da duruyordu.
# Yedi denetim turunun hicbiri bunu goremezdi: sayi degil, kunye degil,
# geometri degil — model ciktisinin metne sizmasi.
# ---------------------------------------------------------------------------
print("### 9 · SIZAN ASISTAN CUMLESI (K-118)\n")
_SIZINTI = re.compile(
    r"^[ \t]*(I have|I'll|I will|I'm going to|Let me|I need to|Now I|I've|"
    r"Here's what I|I should|Perfect[.!]|Great[.!]|Looking at)\b", re.M)
_bulunan9 = []
for _f in _md_dosyalar() if "_md_dosyalar" in dir() else []:
    pass
_kok_md = []
for _d in ARAMA_SIRASI:
    _yol = os.path.join(KOK, _d)
    if not os.path.isdir(_yol): continue
    for _f in sorted(os.listdir(_yol)):
        if _f.endswith(".md"):
            _kok_md.append(os.path.join(_d, _f))
_gorulen = set()
for _rel in _kok_md:
    _tam = os.path.join(KOK, _rel)
    _anahtar = os.path.basename(_rel)
    if _anahtar in _gorulen: continue
    _gorulen.add(_anahtar)
    try:
        _t9 = open(_tam, encoding="utf-8").read()
    except Exception:
        continue
    for _m9 in _SIZINTI.finditer(_t9):
        _sat = _t9[:_m9.start()].count("\n") + 1
        _icerik = _t9[_m9.start():_t9.find("\n", _m9.start())].strip()
        _bulunan9.append((_rel, _sat, _icerik[:90]))
if _bulunan9:
    print("  ⚠ SIZAN CUMLE: %d" % len(_bulunan9))
    for _r, _s, _c in _bulunan9:
        print("     %s:%d  %s" % (_r, _s, _c))
else:
    print("  (temiz)")
print()


# ---------------------------------------------------------------------------
# 10 · KALEM ETIKETI TAMLIGI  (K-120)
#
# NEDEN: kalemler.py'nin anahtarlari ASCII ve kanonik (K-020); hesap onlara
# gore calisiyor. Portal ise okur yuzeyi. K-120'de portalda "Ummi",
# "Katade", "Medjedovic sozlu kapasite" gibi ham anahtarlar goruldu —
# EKRAN GORUNTUSU yakaladi, olcum goremezdi.
#
# Cozum etiket haritasiydi (kaynak_uret.KALEM_ADI). Risk: yeni bir kalem
# eklenince etiketi unutulur ve okur yine ham anahtar gorur. Bu tur onu
# mekanik kilar.
# ---------------------------------------------------------------------------
print("### 10 · KALEM ETIKETI TAMLIGI (K-120)\n")
try:
    _ku = _yukle("kaynak_uret.py")
    if not _ku:
        print("  ? kaynak_uret.py bulunamadi\n")
    else:
        _eksik10 = _ku.etiketsiz_kalemler()
        _kal10 = _yukle("kalemler.py")
        _n10 = sum(len(v) for v in _kal10.M.values()) if _kal10 else 0
        print("  kalem sayisi        : %d" % _n10)
        print("  gorunen adi tanimli : %d" % (_n10 - len(_eksik10)))
        if _eksik10:
            print("\n  ⚠ GORUNEN ADI OLMAYAN KALEM: %d" % len(_eksik10))
            for _a in _eksik10:
                print("     %s" % _a)
        else:
            print("  (temiz)")
        print()
except Exception as _e:
    print("  ? tur kosulamadi: %s\n" % _e)


# ---------------------------------------------------------------------------
# 11 · PORTAL BOLUM YAPISI  (K-120)
#
# NEDEN: I-67 turunda goruldu ki bazi bolumlerde "Bu bolumu ne curutur"
# blogu hic yoktu — b04, b05, b06, b07. Ucu katsayi tasiyan bolum.
# Yanlislayici, bu arsivin kendi sozlesmesinde zorunlu (El Kitabi §1):
# yanlislanamaz bir iddia kanit tasiyamaz. Yoklugu elle fark edildi;
# bir daha elle fark edilmesini beklemek yontem degil.
#
# KURAL: kalem tasiyan her bolum sayfasi bir yanlislayici blogu tasimali.
# ---------------------------------------------------------------------------
print("### 11 · PORTAL BOLUM YAPISI (K-120)\n")
_yp = _bul("portal.html")
if not _yp:
    print("  ? portal.html bulunamadi\n")
else:
    _tp = open(os.path.join(KOK, _yp), encoding="utf-8").read()
    _bas = [(m.start(), m.group(1)) for m in re.finditer(r'^S\.(b\d+\w*)\s*=\s*\{', _tp, re.M)]
    _bas.append((len(_tp), None))
    # kalem tasiyan bolumler: agirlik:null DEGIL
    _eksik11 = []
    _sayi11 = 0
    for (_i, _bo), (_j, _) in zip(_bas, _bas[1:]):
        if _bo is None: break
        _s = _tp[_i:_j]
        _ag = re.search(r'agirlik:\s*([^,\n]+)', _s)
        _tasir = bool(_ag) and _ag.group(1).strip() not in ("null", "0", "0.0")
        if not _tasir: continue
        _sayi11 += 1
        _bl = [m.group(1) for m in re.finditer(r'\{b:"((?:[^"\\]|\\.)*)"', _s)]
        if not any(("çürütür" in _x) or ("yanlışlayıcı" in _x.lower()) for _x in _bl):
            _eksik11.append(_bo)
    print("  kalem tasiyan bolum sayfasi : %d" % _sayi11)
    print("  yanlislayici blogu olan     : %d" % (_sayi11 - len(_eksik11)))
    if _eksik11:
        print("\n  ⚠ YANLISLAYICI BLOGU OLMAYAN BOLUM: %s" % ", ".join(_eksik11))
    else:
        print("  (temiz)")
    print()


# ---------------------------------------------------------------------------
# 12 · PORTAL BLOK TUTARLILIGI  (K-123)
#
# NEDEN: Faik sordu — "bu yayin index.html'i kim generate ediyor?"
# Cevap zinciri soyle:
#   kalemler.py + kaynak_haritasi.py -> kaynak_uret.py -> portal_enjekte.py
#     -> portal/portal.html -> (senkronda birebir kopya) -> yayin/index.html
#
# Ve soru bir acik buldu: ENJEKTOR ARSIVDE DEGILDI. K-118'den beri
# kullaniliyordu ama oturum konteynerinde duruyordu. kaynak_uret.py HTML'i
# uretiyor, ama onu portalin NERESINE koyacagini bilen sey arsivin
# disindaydi; konteyner silinince zincir kopardi.
#
# Betik arsive alindi. Bu tur ikinci riski kapatiyor: uretilen blok
# portalda ELLE degistirilirse sessizce sapar ve "liste elle yazilmiyor"
# iddiasi yalan olur. Tur her kosuda ikisini karsilastirir.
# ---------------------------------------------------------------------------
print("### 12 · PORTAL BLOK TUTARLILIGI (K-123)\n")
try:
    _pe = _yukle("portal_enjekte.py")
    _rapor12, _fark12 = _pe.isle(yaz=False)
    print("  uretilen blok        : %d" % len(_rapor12))
    print("  portaldakiyle ayni   : %d" % (len(_rapor12) - len(_fark12)))
    if _fark12:
        print("\n  ⚠ SAPAN BLOK: %d  (portal_enjekte.py calistirilmali)" % len(_fark12))
        for _bo, _e, _n, _eu, _yu in _fark12:
            print("     %-6s okuma %s→%s   karakter %s→%s" % (_bo, _e, _n, _eu, _yu))
    else:
        print("  (temiz)")
    print()
except Exception as _e:
    print("  ? tur kosulamadi: %s\n" % _e)


# ---------------------------------------------------------------------------
# 13 · GIT META VERISINDE KISISEL IZ  (K-124)
#
# NEDEN: K-077 kisisel iz taramasi kurmustu ama YALNIZ DOSYA ICERIGINE
# bakiyordu. Yayin oncesi tarama (K-124) calisma agacini temiz buldu, ve
# git gecmisinde 10 commit'in gercek ad + e-posta tasidigini gordu.
# K-062 "notr git kimligi" yazmisti; kural vardi, kontrolu yoktu.
#
# Herkese acik bir depoda git gecmisi klonlanabilir ve e-posta taranabilir;
# push'tan SONRA duzeltmek mumkun degil.
# ---------------------------------------------------------------------------
print("### 13 · GIT META VERISINDE KISISEL IZ (K-124)\n")
_ygit = None
for _d in ("yayin", "."):
    _y = os.path.join(KOK, _d, ".git") if _d != "." else os.path.join(KOK, ".git")
    if os.path.isdir(_y):
        _ygit = os.path.dirname(_y); break
if not _ygit:
    print("  (git deposu yok — atlandi)\n")
else:
    try:
        _out = subprocess.run(
            ["git", "-C", _ygit, "log", "--all", "--format=%an <%ae>%n%cn <%ce>"],
            capture_output=True, text=True, timeout=60).stdout
        _kimlikler = sorted(set(x.strip() for x in _out.splitlines() if x.strip()))
        # notr sayilan kaliplar: yerel/ornek alan adlari
        _NOTR = re.compile(r"@(arsiv\.local|localhost|yerel|example\.com|users\.noreply\.github\.com)>$")
        _supheli = [k for k in _kimlikler if not _NOTR.search(k)]
        print("  ayri commit kimligi : %d" % len(_kimlikler))
        for _k in _kimlikler:
            print("     %s%s" % (_k, "   ⚠" if _k in _supheli else ""))
        if _supheli:
            print("\n  ⚠ NOTR OLMAYAN KIMLIK: %d  (yayin oncesi temizlenmeli — K-062, K-124)" % len(_supheli))
        else:
            print("\n  (temiz)")
        print()
    except Exception as _e:
        print("  ? tur kosulamadi: %s\n" % _e)


# ---------------------------------------------------------------------------
# 14 · YAYIN AGACINDA KISISEL KIMLIK  (K-124)
#
# NEDEN: K-077 kisisel iz taramasi kurmustu ama ELLE kosuluyordu, ve elle
# kosulan bir tarama YAZMADAN ONCE kosar. K-124'te tam da bu oldu: tarama
# temiz cikti, sonra K-124 metni yazildi, ve o metin gercek adi ve
# e-postayi KENDI TABLOSUNA koydu. Kimligi git'ten temizleyen karar,
# kimligi dosyaya yaziyordu.
#
# Bu tur her kosuda taradigi icin "yazmadan once" sorunu yok.
#
# SINIR: desen listesi bu arsive ozeldir; yeni bir kimlik eklenirse
# DESEN'e de eklenmelidir.
# ---------------------------------------------------------------------------
print("### 14 · YAYIN AGACINDA KISISEL KIMLIK (K-124)\n")
_DESEN = re.compile(
    r"(almendi"                                   # soyad
    r"|[A-Za-z0-9._%+-]+@(?!arsiv\.local|localhost|example\.com|users\.noreply)"
    r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}"               # gercek e-posta
    r"|/Users/[A-Za-z0-9._-]+"                    # macOS yerel yol
    r"|C:\\\\Users\\\\[A-Za-z0-9._-]+)",          # Windows yerel yol
    re.I)
# MUAF: YALNIZ bu betigin kendisi. Icindeki desen bir TESPIT KALIBI, veri degil;
# tarayici kendi desenini yakalarsa her kosuda sahte pozitif verir.
# Karar kaydi MUAF DEGIL — en cok sizinti riski tasiyan dosya odur (K-124 §5b).
_MUAF = (os.path.basename(__file__),)

# K-126: BEYAN EDILEN YAZARLIK sizinti degildir. I-82 kapaninca gercek ad
# kunyeye BILEREK girdi; tur onu her kosuda yakalarsa surekli bagiran bir
# kontrol olur, ve surekli bagiran kontrol okunmaz hale gelir — kendi isini
# bitirmis olur. Muafiyet SATIR DUZEYINDE ve DAR: yalnizca kunye
# dosyalarinin yazar/telif satirlari. Ayni dosyalarin geri kalani ve butun
# oteki dosyalar taranmaya devam eder.
# K-128 genislemesi: I-82 kapaninca yalniz kunye dosyalari degil, OKUR
# YUZEYLERI de beyan tasimaya basladi — portalin ayak bilgisindeki imza
# satiri, okur surumunun imza satiri, ve deponun kamuya acik adresi
# (adres hesap adini icerir, K-125 §5b). Bunlar sizinti degil BEYANDIR.
# Muafiyet yine SATIR duzeyinde ve kalibi dar: imza satirlari ve kanonik
# depo/Pages adresi. Ayni dosyalarin geri kalani taranmaya devam eder.
_BEYAN = (
    ("CITATION.cff",  re.compile(r"^\s*-\s*name:")),
    (".zenodo.json",  re.compile(r'^\s*\{\s*"name":')),
    ("LICENSE.md",    re.compile(r"^\s*Telif\s*/\s*Copyright")),
    ("LICENSE-CODE",  re.compile(r"^\s*Copyright|^\s*Telif")),
    # portal ayak bilgisi: imza satiri + depo adresi satiri
    ("index.html",    re.compile(r"<strong>Mizan</strong>.*okur portalı|"
                                 r"github\.com/[A-Za-z0-9._-]+/mizan-kuran-kokeni")),
    # okur surumunun imza satiri
    ("13-okur-surumu.md", re.compile(r"^\*\*Okur sürümü ·")),
)
def _beyan_mi(dosya_adi, satir_metni):
    for _ad, _re in _BEYAN:
        if dosya_adi == _ad and _re.search(satir_metni):
            return True
    return False
_yay = os.path.join(KOK, "yayin")
if not os.path.isdir(_yay):
    print("  (yayin/ agaci yok — atlandi)\n")
else:
    _bulunan14 = []
    for _kok, _dizin, _dosyalar in os.walk(_yay):
        if ".git" in _kok.split(os.sep): continue
        for _f in _dosyalar:
            if _f in _MUAF: continue
            _tam = os.path.join(_kok, _f)
            try:
                _t14 = open(_tam, encoding="utf-8", errors="ignore").read()
            except Exception:
                continue
            _satirlar14 = _t14.split("\n")
            for _m14 in _DESEN.finditer(_t14):
                _sat = _t14[:_m14.start()].count("\n") + 1
                if _beyan_mi(_f, _satirlar14[_sat - 1] if _sat <= len(_satirlar14) else ""):
                    continue          # beyan edilen yazarlik — sizinti degil (K-126)
                _bulunan14.append((os.path.relpath(_tam, KOK), _sat, _m14.group(0)[:60]))
    print("  taranan agac : yayin/")
    if _bulunan14:
        print("\n  ⚠ KISISEL KIMLIK IZI: %d" % len(_bulunan14))
        for _r, _s, _c in _bulunan14[:20]:
            print("     %s:%d  %s" % (_r, _s, _c))
    else:
        print("  (temiz)")
    print()
