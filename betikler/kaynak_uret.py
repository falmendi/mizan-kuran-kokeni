# -*- coding: utf-8 -*-
"""Bolum kaynak listelerini ve K-015 uygunluk turunu URETIR (K-113).
Elle liste yazilmaz; tek dogruluk kaynagi kaynak_haritasi.py + kalemler.py."""
import sys, collections, re
sys.path.insert(0, __file__.rsplit("/",1)[0] if "/" in __file__ else ".")
from kalemler import M
from kaynak_haritasi import OKUMA, KUME_BOLUM, ACIK

KALEM_KUME = {ad: kume for kume, ks in M.items() for ad,_,_,_ in ks}
KALEM_L    = {ad: L    for kume, ks in M.items() for ad,L,_,_ in ks}

def bolumler(kalem, bolum):
    if kalem:
        kume = KALEM_KUME.get(kalem)
        if kume is None: return ["?BILINMEYEN KALEM: %s" % kalem]
        return KUME_BOLUM[kume]
    return [bolum]

def bolum_kaynaklari():
    d = collections.defaultdict(list)
    for kaynak, okunan, kalem, bolum, erisim in OKUMA:
        for b in bolumler(kalem, bolum):
            d[b].append({"kaynak":kaynak,"okunan":okunan,"kalem":kalem,"erisim":erisim})
    return d

def k015():
    """Katsayi tasiyan her kalemin arkasinda okuma var mi?"""
    okunan = collections.Counter()
    for _,_,kalem,_,_ in OKUMA:
        if kalem: okunan[kalem] += 1
    tasiyan = [(ad,L) for ad,L in KALEM_L.items() if abs(L) > 1e-9]
    aciklar  = [(ad,L) for ad,L in tasiyan if okunan[ad] == 0]
    return tasiyan, aciklar, okunan

# ---------------------------------------------------------------------------
# K-127: HESAPLAYICI ORNEK BLOGU
#
# NEDEN URETILIYOR: blok dort toplama kuralinin AYNI kume uzerinde ne yaptigini
# somut sayilarla gosteriyor. Elle yazilsaydi bir katsayi hareketi (ornegin
# K-100'un Stein hareketi) bu ornegi sessizce bayatlatirdi ve okur, kanonik
# tabloyla celisen bir ornek gorurdu — K-108 sinifi. Sayilar kalemler.py'den
# ve bayes_protokol'den her uretimde yeniden hesaplanir.
#
# 09 kumesi secildi cunku UC kuralin farkini tek basina gosteriyor
# (ham != kaynaga gore != mevcut). Isarete gore ayrik kuralinin farki bu
# kumede gorunmuyor (arti tarafta sifir disi kalem yok), o yuzden ikinci
# ornek iki isaretin birden bulundugu 03/05/11 kumesinden aliniyor.
# ---------------------------------------------------------------------------
# K-127: kaynak anahtarlari da kanonik ASCII (K-020); okur yuzeyinde
# Turkce etiketle gorunur — KALEM_ADI'nin kaynak sutunundaki karsiligi.
KAYNAK_ADI = {
    "Arapca kanal":"yazılı Arapça kanal", "Dye":"Dye–Sinaî tartışması",
    "Gilliot":"Gilliot", "alan":"alanın genel kabulü", "anlam kilidi":"anlam kilidi protokolü",
    "apolojetik":"apolojetik literatür", "doktrin":"doktrin tarihi",
    "donem taramasi":"dönem taraması", "epigrafi":"epigrafi",
    "gelenek-ici":"gelenek içi kaynaklar", "isim turetmesi":"isim türetmesi",
    "kaynak tenkidi":"kaynak tenkidi", "kendi olcumumuz":"kendi ölçümümüz",
    "metin-ici":"metin içi kanıt", "on-kayit":"ön-kayıtlı test",
    "paralellik":"paralellik külliyatı", "sozlu kompozisyon":"sözlü kompozisyon çalışmaları",
    "tarihsel dilbilim":"tarihsel dilbilim", "tibbi":"tıbbî literatür",
    "tur":"tür çalışmaları", "yazma":"yazma tanıklığı",
}

ORNEK_KUME  = "09 bilimsel temalar"
ORNEK_KUME2 = "03/05/11 icerik"

def _tr(x):
    return ("%+0.3f" % x).replace(".", ",")

def hesap_ornek():
    from bayes_protokol import grup_L
    # KALEM_ADI bu modulun kendi sozlugu (K-120, asagida tanimli); Python
    # globalleri cagri aninda cozdugu icin sonra tanimlanmis olmasi sorun degil.
    # Ilk denemede kalemler.py'den import edilmeye calisildi, orada yok, ve
    # okur yuzeyinde kanonik ASCII anahtar gorundu — K-120'nin duzelttigi hata.
    _AD = KALEM_ADI
    it  = M[ORNEK_KUME]
    vals = [L for _, L, _, _ in it]
    gr = collections.OrderedDict()
    for ad, L, _b, kaynak in it:
        gr.setdefault(kaynak, []).append(L)
    ham    = sum(vals)
    kaynak_ = sum(grup_L(v) for v in gr.values())
    mevcut = grup_L(vals)
    isaret = grup_L([v for v in vals if v < 0]) + grup_L([v for v in vals if v > 0])

    it2   = M[ORNEK_KUME2]
    v2    = [L for _, L, _, _ in it2]
    neg   = [v for v in v2 if v < 0]
    poz   = [v for v in v2 if v > 0]
    isaret2 = grup_L(neg) + grup_L(poz)
    mevcut2 = grup_L(v2)

    tasiyan = [(ad, L, k) for ad, L, _b, k in it if abs(L) > 1e-9]
    h = []
    h.append('<p>Dört kural soyut değil. Aşağıda <strong>aynı altı kalem</strong> '
             '(9. küme, bilimsel temalar) dört kuralın her birinden geçiriliyor; '
             'aynı veri üç farklı toplam veriyor. Tablo elle yazılmıyor, '
             '<span class="mono">kalemler.py</span>\'den üretiliyor.</p>')
    h.append('<div class="tablo-sar"><table><thead><tr><th>Kalem</th>'
             '<th class="sag">Değer</th><th>Kaynağı</th></tr></thead><tbody>')
    for ad, L, k in tasiyan:
        h.append('<tr><td>%s</td><td class="sag mono">%s</td><td class="terim">%s</td></tr>'
                 % (_AD.get(ad, ad), _tr(L), KAYNAK_ADI.get(k, k)))
    h.append('<tr><td class="terim">(sıfır bantlı %d kalem daha)</td>'
             '<td class="sag mono">0,000</td><td class="terim">—</td></tr>'
             % (len(it) - len(tasiyan)))
    h.append('</tbody></table></div>')
    h.append('<div class="tablo-sar"><table><thead><tr><th>Kural</th>'
             '<th class="sag">Bu kümede</th><th>Neden</th></tr></thead><tbody>')
    h.append('<tr><td><strong>Ham toplam</strong></td><td class="sag mono">%s</td>'
             '<td>Üçü de tam sayılır; hiçbiri ötekinin tekrarı kabul edilmez.</td></tr>' % _tr(ham))
    h.append('<tr><td><strong>Kaynağa göre gruplu</strong></td><td class="sag mono">%s</td>'
             '<td>İki ağır kalem <strong>aynı dönem taramasından</strong> çıkıyor, tek grup sayılıyor; '
             'üçüncüsü başka kaynaktan geldiği için ayrı duruyor.</td></tr>' % _tr(kaynak_))
    h.append('<tr><td><strong>Mevcut (baskın + 0.3·Σ)</strong></td><td class="sag mono">%s</td>'
             '<td>En ağır kalem tam, kümedeki diğerleri %%30. Sebep: '
             '<em>"embriyoloji o dönemde biliniyordu"</em> ile <em>"kozmoloji o dönemde biliniyordu"</em> '
             'büyük ölçüde aynı olgu — o bilginin ulaşılabilir olması. İkisini de tam saymak '
             'o olguyu iki kez saymaktır.</td></tr>' % _tr(mevcut))
    h.append('<tr><td><strong>İşarete göre ayrık</strong></td><td class="sag mono">%s</td>'
             '<td>Bu kümede <strong>artı tarafta ağırlık taşıyan kalem yok</strong>, '
             'o yüzden mevcut kuralla aynı çıkıyor. Bu kuralın farkı aşağıda görülüyor.</td></tr>' % _tr(isaret))
    h.append('</tbody></table></div>')
    h.append('<p><strong>İşarete göre ayrık kuralının farkı</strong>, tek küme içinde iki yönün '
             'birden bulunduğu yerde çıkıyor — 3/5/11 içerik paralelliği kümesi: aleyhteki '
             '%d kalem kendi aralarında indiriliyor (<span class="mono">%s</span>), lehteki %d kalem '
             'kendi aralarında (<span class="mono">%s</span>), sonra toplanıyor: '
             '<span class="mono">%s</span>. Aynı küme mevcut kuralda <span class="mono">%s</span>. '
             'Fark şu: <strong>kalabalık taraf, sırf kalabalık olduğu için ötekini ezemiyor.</strong></p>'
             % (len(neg), _tr(grup_L(neg)), len(poz), _tr(grup_L(poz)),
                _tr(isaret2), _tr(mevcut2)))
    return "\n".join(h)


if __name__ == "__main__":
    d = bolum_kaynaklari()
    print("### BOLUM BASINA KAYNAK\n")
    for b in sorted(d):
        print("── Bölüm %s  (%d kaynak)" % (b, len(d[b])))
        for x in sorted(d[b], key=lambda y:(y["kalem"] or "zzz", y["kaynak"])):
            print("    %-72s | %s" % (x["kaynak"][:72], (x["kalem"] or "—")[:40]))
        print()
    tasiyan, aciklar, okunan = k015()
    print("### K-015 UYGUNLUK TURU\n")
    print("  katsayi tasiyan kalem : %d" % len(tasiyan))
    print("  arkasinda okuma OLAN  : %d" % (len(tasiyan)-len(aciklar)))
    if aciklar:
        print("\n  ⚠ ARKASINDA KAYITLI OKUMA OLMAYAN KALEM: %d" % len(aciklar))
        for ad,L in sorted(aciklar, key=lambda x:-abs(x[1])):
            print("     %+0.3f  %-46s [%s]" % (L, ad, KALEM_KUME[ad]))
    else:
        print("  (temiz)")

# ---------------------------------------------------------------------------
def portal_blok(b):
    """Bir bolumun kaynak listesini portal derin-katman HTML'i olarak uretir."""
    d = bolum_kaynaklari().get(b, [])
    if not d: return None
    # kaleme gore grupla; kalemsizler sona
    g = collections.OrderedDict()
    for x in sorted(d, key=lambda y: (y["kalem"] is None, y["kalem"] or "", y["kaynak"])):
        g.setdefault(x["kalem"], []).append(x)
    CIP = {"açık erişim":"dusuk","temin":"dusuk","tenkitli baskı":"dusuk","dijital külliyat":"dusuk",
           "birincil belge":"dusuk","kütüphane taraması":"dusuk","doğrudan":"dusuk",
           "inceleme nesnesi":"dusuk","önizleme":"notr","kısmî":"notr",
           "doğrulanmadı":"acik","erişilemedi":"acik","⚠ adressiz":"acik"}
    h = ['<p>Bu bölümün sonucunu taşıyan okumalar. Her satır bir <strong>kanıt kalemine</strong> bağlı; '
         'kalemi olmayanlar bölümün bağlam okumasıdır. Liste elle yazılmıyor, '
         '<span class="mono">kaynak_haritasi.py</span>\'den üretiliyor.</p>']
    for kalem, xs in g.items():
        # K-120: okur yuzeyinde kanonik ASCII anahtar degil, Turkce etiket
        bas = ('Kalem: <strong>%s</strong> <span class="mono">%+0.2f</span>'
               % (KALEM_ADI.get(kalem, kalem), KALEM_L.get(kalem,0.0))
               if kalem else '<strong>Bağlam okumaları</strong> <span class="terim">(tek bir kaleme bağlı değil)</span>')
        h.append('<h4 style="margin-top:22px">%s</h4>' % bas)
        h.append('<ul class="kunye">')
        for x in xs:
            h.append('<li><span class="cip %s">%s</span><div><strong>%s</strong> — %s</div></li>'
                     % (CIP.get(x["erisim"],"notr"), x["erisim"], x["kaynak"], x["okunan"]))
        h.append('</ul>')
    # ACIK kunyeler: okunmayan da gorunur olmali (El Kitabi §3)
    ac = [x for x in ACIK if x[3] == b]
    if ac:
        h.append('<h4 style="margin-top:26px">Açık künyeler <span class="terim">(bu bölümde okunmamış olanlar)</span></h4>')
        h.append('<p class="alt">Arşivin kuralı: okunamayan kaynak gizlenmez, sayısıyla birlikte yayımlanır.</p>')
        h.append('<ul class="kunye">')
        for kaynak, durum, neden, _, kalem in ac:
            ek = (' <span class="terim">— kalem: %s</span>' % KALEM_ADI.get(kalem, kalem)) if kalem else ''
            h.append('<li><span class="cip acik">%s</span><div><strong>%s</strong>%s<br>%s</div></li>'
                     % (durum, kaynak, ek, neden))
        h.append('</ul>')
    ham = "\n".join(h)
    # markdown `kod` -> <code>kod</code>  (kacistan ONCE, yoksa backtick metne sizar)
    ham = re.sub(r"`([^`]+)`", r"<code>\1</code>", ham)
    # markdown vurgu -> HTML.  (K-118: portalda YILDIZLAR gorunuyordu; ekran
    # goruntusu yakaladi. K-119: ic ice vurgu da var — **Yazar, *Eser* s.**;
    # once KALIN (ici *  icerebilir), sonra EGIK. Sirasi onemli.)
    ham = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", ham)
    ham = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", ham)
    # Blok bir JS SABLON DIZESI icine giriyor: backtick ve ${ kacisla yazilmali.
    # (Ilk denemede `ashaar` kaynak adindaki backtick sablonu kirdi — node --check yakaladi.)
    return ham.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${")

# ---------------------------------------------------------------------------
# KALEM GORUNEN ADLARI  (K-120)
#
# kalemler.py TEK DOGRULUK KAYNAGI (K-020) ve anahtarlari ASCII; hesap
# betikleri bu anahtarlara gore calisiyor, degistirilemezler. Ama portal bir
# OKUR yuzeyi: "Ummi", "Katade", "Medjedovic sozlu kapasite" gibi anahtarlar
# okura ham koddan sizmis gibi duruyor (ekran goruntusu yakaladi).
#
# Cozum: anahtar degil ETIKET ekleniyor. Anahtar kanonik kalir, okur Turkce
# gorur. Eksik etiket sessizce gecmesin diye denetim turu 10 bunu sinar.
# ---------------------------------------------------------------------------
KALEM_ADI = {
 # 01 metin aktarimi
 "San'a' C-1":                    "Ṣanʿāʾ C-1 palimpsesti",
 "Grafiti bicim varyantlari":     "Grafitilerde biçim varyantları",
 "Imbert ters-etki":              "Imbert'in ters etki uyarısı",
 "Grafiti anlam varyanti 0":      "Grafitilerde anlam varyantı sıfır",
 "C14+rasm arketip":              "Radyokarbon ve resm: tek erken arketip",
 # 04 dil
 "Tur donusumu":                  "Tür dönüşümü (kâhin secîsinden)",
 "Stilometri (kendi olcumumuz)":  "Stilometrik homojenlik (kendi ölçümümüz)",
 "I'caz gec":                     "İʿcâz doktrini geç doğdu",
 "van Putten Hicazi":             "van Putten: Hicâzî lehçe izleri",
 "Aramice arkaik":                "Aramîce ödünçlemelerde arkaik fonoloji",
 # 04 sayisal
 "On-kayitli test — NULL":        "Ön-kayıtlı sayısal testler: hiçbir yöne yazmadı",
 # 03/05/11 icerik
 "Paralellik kulliyati (kova 3)": "Paralellik külliyatı (ortak Geç Antik havuz)",
 "Dye Q19 provenans+formation [Sana'a 1]":
                                  "Dye: Q 19'un provenansı ve oluşumu",
 "Gilliot informant/targum":      "Gilliot: bilgi verici ve targum kanalı",
 "Recasting":                     "Medine hukukunun yeniden dökümü (recasting)",
 "Azar < Ibranice Elizer (baskin gorus) YENI":
                                  "Âzer adı: İbranice Eliezer'den (baskın görüş)",
 "Ayrintili Incili anlatinin kanali: mekanizma GOSTERILMIYOR":
                                  "Ayrıntılı İncilî anlatının kanalı: mekanizma gösterilmiyor",
 "'Hata/karisiklik' terki":       "\"Hata ve karışıklık\" tezinin terk edilmesi",
 "Yazili Arapca kanal belgelenmemis":
                                  "Yazılı Arapça kanal belgelenmemiş",
 "Sinai karsi-hucumu":            "Sinai'nin karşı hücumu",
 "Tektanrici ortam: organik yayilim mekanizmasi belgelendi":
                                  "Tektanrıcı ortam: organik yayılım mekanizması belgelendi",
 # 06/07 biyografik
 "Medjedovic sozlu kapasite":     "Međedović: ölçülmüş sözlü kompozisyon kapasitesi",
 "Uygun vahiy":                   "\"İşine gelen vahiy\" itirazı (33:37, 33:50)",
 "Ummi":                          "\"Ümmî\" argümanı (kendi elimizle kaldırıldı)",
 "Aleyhte pasajlar (H5'e atil)":  "Aleyhte pasajlar (samimi deneyim modeline karşı atıl)",
 "Kaynak temeli Peters":          "Siyer kaynak temeli (Peters)",
 "Okuryazarlik Stein":            "Hicaz okuryazarlık zemini (Stein)",
 "Patolojik model elendi":        "Patolojik açıklama modeli elendi",
 # 09 bilimsel temalar
 "Embriyoloji donemde mevcut":    "Embriyoloji: bilgi dönemde mevcuttu",
 "Kozmoloji donemde mevcut":      "Kozmoloji: kilitli anlamlar dönemin kozmografyası",
 "86:7 anatomik":                 "86:7'nin anatomik okuması",
 "Kova A=0 uc metinde de":        "Güçlü kova üç metinde de boş",
 "Bucaille/Moore [K-005]":        "Bucaille ve Moore'un iç tutarsızlıkları",
 "Katade":                        "Gelenek içi en erken itiraz (Ḳatâde, ö. 117/735)",
}


def kalem_tablosu():
    """b08 icin 34 kalemin tam tablosunu HTML olarak uretir."""
    satir = []
    for kume, ks in M.items():
        ilk = True
        for ad, L, bant, _ in sorted(ks, key=lambda x: x[1]):
            kutu = ('<td rowspan="%d"><strong>%s</strong></td>' % (len(ks), kume)) if ilk else ""
            oyn = "—" if bant[0] == bant[1] else "%+0.2f … %+0.2f" % bant
            satir.append('<tr>%s<td>%s</td><td class="sag mono">%+0.2f</td><td class="sag mono">%s</td></tr>'
                         % (kutu, KALEM_ADI.get(ad, ad), L, oyn))
            ilk = False
    return "\n".join(satir)


def etiketsiz_kalemler():
    """Gorunen adi tanimlanmamis kalemler (denetim turu 10 bunu okur)."""
    return sorted(ad for ks in M.values() for ad, _, _, _ in ks if ad not in KALEM_ADI)
