# -*- coding: utf-8 -*-
"""OKUMA -> KALEM -> KUME -> BOLUM haritasi  (K-113).

NEDEN VAR
  "Bu bolumdeki sonuca neleri okuyarak vardik?" sorusunun cevabi arsivde
  vardi ama YANLIS EKSENDE: 12d okumayi TURUNE gore diziyor (tam / yarim /
  erisilemedi), bolume gore degil. K numarasindan otomatik eslemek denendi
  ve BASARISIZ oldu: bir karar govdesi onlarca seyden soz ediyor, regex
  81 satira 283 atama yapti. Kaynagin ADI da yetmiyor (Sinai ve Tesei'nin
  Zulkarneyn makalesi 09'a dusuyordu, ikisi de 03'e ait).

COZUM
  Satiri bolume degil KALEME baglamak. Zincirin uc halkasindan ikisi zaten
  veri: kalem->kume kalemler.py'nin anahtari, kume->bolum asagidaki sabit
  esleme. Eklenen tek halka: okuma->kalem.

NE ACIYOR
  1) Bolum kaynak listesi kendini uretir.
  2) K-015 ("bir kalem birincil metni okunana kadar agirlik tasimaz")
     MEKANIK OLARAK SINANABILIR hale gelir — bugun sadece beyan.
  3) Bir katsayi sorgulaninca "bu sayiyi hangi okuma tasiyor" aninda cikar.
  4) Kendini bakimlar: kalem kume degistirirse bolum otomatik takip eder.

ALAN
  kalem : kalemler.py'deki ad, ya da None (baglam/yontem okumasi)
  bolum : yalniz kalem None iken doldurulur; aksi halde kumeden turer
"""

KUME_BOLUM = {
    "01 metin aktarimi": ["01"],
    "04 dil":            ["04"],
    "04 sayisal":        ["04"],
    "03/05/11 icerik":   ["03"],
    "06/07 biyografik":  ["06", "07"],
    "09 bilimsel temalar": ["09"],
}

# (kaynak, okunan, kalem | None, bolum-eger-kalem-yoksa, erisim)
OKUMA = [
 ("Sinai, \"The Christian Elephant in the Meccan Room\", JIQSA 9/1 (2024): 57-118",
  "tamamı; Excursus 1 (94-109) ve 2 (110-113) ayrı ayrı", "Sinai karsi-hucumu", None, "açık erişim"),
 ("Dye, \"The Qur'anic Mary and the Chronology of the Qur'ān\" (2023): 159-201",
  "tamamı ve altı ek", "Dye Q19 provenans+formation [Sana'a 1]", None, "açık erişim"),
 ("Little, \"On the Historicity of ʿUthmān's Canonization\", JIQSA 10/1 (2025): 102-172",
  "tamamı", "C14+rasm arketip", None, "açık erişim"),
 ("Goudarzi, \"Worship, Monotheism and the Qurʾān's Cultic Decalogue\", JIQSA 8/1 (2023): 30-71",
  "tamamı", None, "03", "temin"),
 ("Lange, \"Qurʾanic Anosmia\", Non Sola Scriptura böl. 2 (23-43)", "tamamı", None, "03", "temin"),
 ("Savant, Non Sola Scriptura böl. 15", "tamamı", None, "03", "temin"),
 ("Zellentin, fasād fī l-arḍ makalesi, JIQSA (2025)", "tamamı, 46 s.", None, "03", "temin"),
 ("Klar, \"Structural Dividers in the Qur'an\", giriş bölümü (2021): 1-24", "tamamı", None, "04", "önizleme"),
 ("İskenderoğlu, Decharneux değerlendirmesi, ICMR (2023)", "tamamı", None, "03", "temin"),
 ("Al-Jallad & Sidky, \"Late Antique Allāh\", AAE (2026): 1-10",
  "tamamı", "Tektanrici ortam: organik yayilim mekanizmasi belgelendi", None, "açık erişim"),
 ("Al-Jallad & Sidky, aynı makale — KAPSAM SINIRI paragrafı",
  "yazarların kendi sınırı: diriliş ve ayrıntılı eskatoloji \"alansal yayılımla\" geçemeyecek kadar yabancı",
  "Ayrintili Incili anlatinin kanali: mekanizma GOSTERILMIYOR", None, "açık erişim"),
 ("Tesei, \"Some Cosmological Notions from Late Antiquity in Q 18:60-65\", JAOS 135/1 (2015): 19-32",
  "tamamı; kullanılan yerler 26, 28, dn. 55 (30)", "Kozmoloji donemde mevcut", None, "açık erişim"),
 ("Reynolds, Cuypers Le festin değerlendirmesi, 427-433", "tamamı", None, "03", "açık erişim"),
 ("Firestone, Encyclopaedia of the Qurʾān I: 192-193, \"Azar\" maddesi",
  "maddenin tamamı", "Azar < Ibranice Elizer (baskin gorus) YENI", None, "kütüphane taraması"),
 ("Kiel makalesi", "birincil metin", None, "03", "doğrudan"),
 ("Dye, \"Le corpus coranique. Questions autour de sa canonisation\" (2019): 847-918",
  "bölümün tamamı", None, "01", "temin"),
 ("Imbert, üç grafiti yayını (Arabica 2000 · REMMM 2011 · CRAI 2013)",
  "üçü de tamamı", "Grafiti anlam varyanti 0", None, "temin"),
 ("Imbert, aynı üç yayın — ters-etki okuması", "üçü de tamamı", "Imbert ters-etki", None, "temin"),
 ("Imbert, aynı üç yayın — biçim varyantları ve peygamberî figür gelişimi",
  "§3 tablosu · CRAI G2 · REMMM G5", "Grafiti bicim varyantlari", None, "temin"),
 ("Fondation Cousteau'nun 2 Kasım 1991 tarihli yazısı",
  "yazının tamamı, fotokopi ve çeviri", "Kozmoloji donemde mevcut", None, "açık erişim"),
 ("Zahniser, \"The Miraculous Birth Stories in Sūrat Maryam\", in Klar (2021): 92-140",
  "bölümün tamamı + cilt geneli tarandı", None, "03", "temin"),
 ("Tesei, \"'And they ask you about Dhū-l-Qarnayn'\", RSO 98/4 (2025): 43-50",
  "tamamı", "Paralellik kulliyati (kova 3)", None, "temin"),
 ("Sidky, \"On the Regionality of Qurʾānic Codices\", JIQSA 5 (2020): 133-210",
  "tamamı, 78 s.", "C14+rasm arketip", None, "temin"),
 ("Dye, \"Lieux saints communs, partagés ou confisqués\" (2012): 55-121",
  "tamamı, 67 s., Fransızca", "Dye Q19 provenans+formation [Sana'a 1]", None, "temin"),
 ("Cellard, \"The Ṣanʿāʾ Palimpsest: Materializing the Codices\", JNES 80/1 (2021): 1-30",
  "tamamı; seksen folyonun kodikolojik analizi", "San'a' C-1", None, "temin"),
 ("Watt, Muhammad: Prophet and Statesman (1961): 237-240", "bölümün tamamı", None, "07", "temin"),
 ("van Putten, \"'The Grace of God' as evidence for a written Uthmanic archetype\", BSOAS 82/2 (2019): 271-288",
  "tamamı; ortak imlâ argümanı, iki istisnasıyla", "C14+rasm arketip", None, "açık erişim"),
 ("van Putten, Quranic Arabic, Brill 2022", "374 s. tamamı; kafiye ve iki izoglos tablosu",
  "van Putten Hicazi", None, "açık erişim"),
 ("van Putten, \"Classical and Modern Standard Arabic\" (2020)", "69 vd.; Aramîce ödünçlemelerin arkaik fonolojisi",
  "Aramice arkaik", None, "açık erişim"),
 ("Flowers, \"Reconsidering Qurʾanic Genre\", JQS 20.2 (2018): 19-46",
  "tamamı, 28 s.; sonuç, yapısal döküm ve dn. 45", "Tur donusumu", None, "temin"),
 ("Stein, \"Literacy in Pre-Islamic Arabia\" (2010): 255-280",
  "tamamı, 26 s.; sonuç paragrafı ve üç ihtiyat kaydı", "Okuryazarlik Stein", None, "temin"),
 ("Stewart, \"Speech Genres and Interpretation of the Qurʾan\", Religions 12/7 (2021)",
  "tamamı, 34 s.; tür listesi ve sonuç", "Tur donusumu", None, "açık erişim"),
 ("Stewart, \"Introductory Oaths and the Question of Composite Surahs\", in Klar (2021): 267-337",
  "tamamı, 70 s.; 274, 285-286, 288, 324-326", "Tur donusumu", None, "temin"),
 ("Aziz, \"Did Prophet Mohammad have epilepsy? A neurological analysis\" (2020)",
  "tamamı, 6 s.; filolojik hata, terminolojik sessizlik, sonuç", "Patolojik model elendi", None, "açık erişim"),
 ("Međedović, \"Osman Delibegović i Pavičević Luka\" — saha el yazması, iki cilt, 721 s.",
  "kapsam beyanlı; son satır numarası 13.345", "Medjedovic sozlu kapasite", None, "birincil belge"),
 ("Međedović, \"Smailagić Meho\" Text No. 35 — 1950 yeniden icrası, daktilo, 341 s.",
  "kapsam beyanlı; 8.488 dize + ozanın röportajı", "Medjedovic sozlu kapasite", None, "birincil belge"),
 ("Tamer (ed.), Die Koranhermeneutik von Günter Lüling, De Gruyter 2019",
  "tam cilt, sayfa kaydı yok", "Yazili Arapca kanal belgelenmemis", None, "temin"),
 ("Zellentin, in Tamer (ed.) 2019", "176, 184, dn. 20", None, "03", "temin"),
 ("Prémare, Les fondations de l'islam, Seuil 2002", "tam metin; 268, 296, 325", None, "03", "temin"),
 ("Sinai, BSOAS 77/2 (2014)", "tam metin, sayfa kaydı yok", None, "03", "temin"),
 ("Sinai, Key Terms of the Qur'an, Princeton UP 2023", "üç madde", None, "03", "temin"),
 ("Gilliot ×2 — REMMM 129: 31-56 · in Reynolds (ed.), The Qur'ān in its Historical Context",
  "iki metin de tam, sayfa kaydı yok", "Gilliot informant/targum", None, "temin"),
 ("Gobillot, Pardès 2011/2, no. 50: 131-154", "tam metin; puanlanmadı, akademik resepsiyonu sıfır", None, "03", "temin"),
 ("Neuwirth, Koranforschung — Nottingham taslağı", "taslağın tamamı", None, "03", "temin"),
 ("Taberî, Câmiʿu'l-beyân", "18:86 tam metin; iki kıraat ve hakem rivayeti", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Taberî", "13:2 — iki kavil ve kendi tercihi", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Taberî", "55:19-20 — görüşler ve kendi tercihi \"gök denizi ve yer denizi\"", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Taberî", "25:53 — \"berzah kara olsaydı ortada merc olmazdı\"", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Kurtubî, el-Câmiʿ", "13:2 · 55:19-20 (beş rakip okuma) · 25:53", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Râzî, Mefâtîhu'l-gayb", "21:32-34 tam metin; \"rasatlarla sabittir\"", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("İbn Kesîr", "25:53 — tatlı bir denizin varlığını yadsıyor", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Sâhib b. Abbâd, el-Muhît", "55:19-20 üzerine kayıt", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Sekiz klasik sözlük (Kitâbü'l-Ayn · Sıhâh · Muhkem · Esâs · Lisân · Tâc · Mısbâh · Lane)",
  "`و ت د` maddesi sekizinde birden", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Sözlük hattı", "`برزخ` ve `مرج` maddeleri", "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 # K-114 — Faik'in iki yeni adayi; ikisi de KOVA C, kalem uretmedi.
 # Elenen aday kalem uretmez ama OKUMA yine de kayda gecer (negatif bulgu da bulgudur).
 ("Cevherî *Sıhâh* · İbn Manzûr *Lisân* (`بنن`)", "`بنان` maddesi: \"parmak uçları\" ve \"parmaklar\" iki okuma; Câbir'in Uhud naklı",
  None, "09", "dijital külliyat"),
 ("Taberî · Kurtubî · İbn Kesîr · Bagavî · Sa'dî", "75:3-4 — İbn Abbâs naklı \"deve ayağı gibi\"; *sülâmiyyât* okuması",
  None, "09", "dijital külliyat"),
 ("Halîl b. Ahmed *Kitâbü'l-Ayn* · Sâhib b. Abbâd *el-Muhît* · Lane (`ذر`)",
  "`ذرّة`: \"küçük karıncalar\" · \"güneş ışığındaki toz zerrecikleri\"", None, "09", "dijital külliyat"),
 ("Brock, \"Sergios of Reshʿayna (d. 536)\", *GEDSH*",
  "maddenin tamamı; Galen'in Süryaniceye aktarımı ve Hunayn'ın atfı",
  "Embriyoloji donemde mevcut", None, "açık erişim"),

 # ---------------------------------------------------------------------------
 # 11 SIMETRI TESTI  (K-117) — bu okumalarin HICBIRI 12d'de yoktu.
 # 11 ailesi 290 KB, 19 birincil kaynak ailesi, 1.786 Ibranice metin blogu,
 # 61 ayri ayet lokusu. Okuma kaydi bu bolumu bastan sona atlamis.
 # K-095'in bulduğu desenin en buyuk ornegi: arsiv KENDI okumasini eksik saymis,
 # ve tam da SIMETRI testinin okumasini — yani "ayni olcuyu uc metne birden
 # uyguladik" iddiasinin dayanagini.
 # ---------------------------------------------------------------------------
 ("Klasik Yahudi şerh hattı: **Raşi · Radak · İbn Ezra · Ramban · Ralbag · Metsudat David**",
  "61 ayrı ayet lokusu üzerine şerhler; 1.786 İbranice metin bloğu doğrudan alıntılandı "
  "(Mez. 75:4 · 104:5 · Eyüp 9:6 · 26:7 · 38:31 · İşa. 40:22 · Yar. 1:6 · 7:11 · 30:37 vd.)",
  None, "11", "dijital külliyat"),
 ("**Septuaginta** ve **Vulgata**", "karşılaştırmalı okumalar; 27 + 12 anma", None, "11", "dijital külliyat"),
 ("**Talmud** (Berakhot 58b vd.) ve **Midraş** (Bereşit Rabba)",
  "takımyıldız, gök kubbe ve yaratılış pasajları", None, "11", "dijital külliyat"),
 ("**Plinius, *Naturalis Historia* 2.56**",
  "güneş tutulması yalnız kavuşumda, ay tutulması yalnız dolunayda — MS 77 tarihli açık ifade",
  None, "11", "birincil metin"),
 ("**Aristoteles, *Meteorologica* I.9 ve *De Caelo* II.14**",
  "su döngüsü ve yerin küreselliği kanıtları; MÖ 4. yy'dan MS 7. yy'a Yunan-Süryani müfredatının çekirdeği",
  None, "11", "birincil metin"),
 ("**Batlamyus, *Almagest* I.4-I.6**",
  "küresel yer · merkezî yer · nokta-oranlı yer; başlıklar doğrulandı", None, "11", "birincil metin"),
 ("**Anaksimandros · Epikuros · Lucretius** tanıklıkları",
  "yerin desteksiz asılı olması ve sayısız dünya doktrini; dönem taramasının Yunan ayağı "
  "*(Epikuros'un tam § künyesi DOĞRULANMADI listesinde)*", None, "11", "ikincil üzerinden"),
 ("INTERPOL, *A History of Fingerprints*", "parmak izinin işaret olarak kullanım tarihi; MS 650 *Yung-Hwui*; Grew 1684 → Galton 1892",
  None, "09", "açık erişim"),
 ("Zemahşerî, el-Keşşâf", "86:7 — \"el-ʿazm ve'l-ʿasab erkekten, et ve kan kadından\"",
  "86:7 anatomik", None, "dijital külliyat"),
 ("Râzî, Mefâtîhu'l-gayb", "86:7 — aynı doktrini aktarıyor", "86:7 anatomik", None, "dijital külliyat"),
 ("Taberî", "23:14 — İbn Mes'ûd kıraati \"ʿazman ve ʿasaban, sonra ona et giydirdik\"",
  "86:7 anatomik", None, "dijital külliyat"),
 ("Kitâbü'l-Ayn", "`أمم` ve `أمي` maddeleri", "Ummi", None, "dijital külliyat"),
 ("Kur'an metni — 33:37 ve 33:50", "\"yalnız sana mahsus olmak üzere, diğer mü'minlere değil\"; faile özel istisna metnin kendisinde",
  "Uygun vahiy", None, "inceleme nesnesi"),
 ("Kur'an Korpusu", "`البحرين` beş geçişi (18:60 · 25:53 · 27:61 · 35:12 · 55:19)",
  "Kozmoloji donemde mevcut", None, "dijital külliyat"),
 ("Quranic Arabic Corpus (Dukes)", "kelime sayımı konvansiyonu", None, "05", "dijital külliyat"),
 ("`ashaar` veri kümesi model kartı", "kaynak ve dönem etiketleri", "On-kayitli test — NULL", None, "dijital külliyat"),
 ("Galenos, De semine, CMG V 3,1 (De Lacy 1992)",
  "I 9,2-10 (ss. 93, 95) ve I 10,13 (s. 101)", "Embriyoloji donemde mevcut", None, "tenkitli baskı"),
 ("Soranos, Gynaecia 1.39.1", "pasajın künyesi; baskı sayfası doğrulanmadı", "Embriyoloji donemde mevcut", None, "kısmî"),
 ("Bell, The Origin of Islam in its Christian Environment (1926), 238 s.",
  "1-106 ve 134-154; iki ders hâlâ okunmadı", None, "03", "kısmî"),
 ("Goudarzi, \"The Eucharist in the Qurʾan\", ICMR 34/2 (2023)", "113-114 ve özet; gövde elde yok", None, "03", "kısmî"),
 ("Sinai, \"Processes of Literary Growth and Editorial Expansion\"", "yalnız 69-70", None, "03", "kısmî"),
 ("Dye, \"The Qur'ān and its Hypertextuality in Light of Redaction Criticism\"",
  "s. 12 ve dn. 51-52", "Dye Q19 provenans+formation [Sana'a 1]", None, "kısmî"),
 ("Dye, \"Le corpus coranique : contexte et composition\" (2019): 735-826", "bölüm okundu", None, "03", "kısmî"),
 ("Decharneux, Creation and Contemplation, De Gruyter 2023", "resmî 30 sayfalık önizleme", None, "03", "önizleme"),
 ("Klar (ed.), Structural Dividers in the Qur'an", "109 sayfalık önizleme", None, "04", "önizleme"),
 ("Zellentin, Law Beyond Israel, OUP 2022", "künye ikinci elden; sayfa aralığı doğrulanmadı", None, "03", "doğrulanmadı"),
 ("Stefanidis, \"The Qur'an Made Linear\", JQS (2008)", "erişilemedi; üç akademik uç hız sınırı verdi", None, "04", "erişilemedi"),
 ("Sinai, bir cildin 10. bölümü (365-402)", "erişilemedi; yalnız yazardan istenebiliyor", None, "03", "erişilemedi"),
 ("Stewart, \"Approaches to the Investigation of Speech Genres\", JQS 24/1 (2022)",
  "TEMİN EDİLEMEDİ; kalemin dayanağı K-105'te Klar cildinden karşılandı", "Tur donusumu", None, "erişilemedi"),
 ("Foley 2005 · SCHS c. 3-4, c. 6", "TEMİN EDİLEMEDİ; birincil el yazması K-102/104'te geldi",
  "Medjedovic sozlu kapasite", None, "erişilemedi"),
 # ---------------------------------------------------------------------------
 # I-69 TARAMASI  (K-118) — 12d'nin disinda kalmis BES okuma ailesi.
 # K-095 bir dosya bulmustu (03b), K-117 bir bolum ailesi (11), bu tur BES aile.
 # Desen ayni: okuma yapildi, sonucu kullanildi, kaydi ayri dosyaya dusmedi.
 # ---------------------------------------------------------------------------

 # --- A · DORT TEST KORPUSU (04 dil + 04 sayisal kumelerinin BUTUN verisi) ---
 ("**Kur'an — `t_quran.json` (Hafs/rasm tabanı), 114 sure**",
  "tamamı; `parse.py` `norm_ar` normalizasyonuyla", None, "04", "dijital nüsha"),
 ("**Kur'an — Tanzil Uthmânî ve Tanzil Simple (iki imlâ)**",
  "ikisi de tamamı; sürüm hassasiyeti testi imlâya dayanıklı çıktı", None, "04", "tanzil.net"),
 ("**Tanah — Westminster Leningrad Codex (WLC), OSIS XML, 39 kitap**",
  "tamamı; ünsüz iskelete indirgenmiş", None, "04", "openscriptures/morphhb (GitHub)"),
 ("**Tanah — MAM / Halep geleneği**",
  "karşılaştırma sürümü; WLC ile sonuç farkı yok", None, "04", "Sefaria API"),
 ("**Yeni Ahit — Nestle 1904 morfolojik metin**",
  "tamamı; aksansız küçük harfe indirgenmiş", None, "04", "dijital nüsha"),
 ("**Buhârî — LK-Hadith-Corpus** (Leeds Üniversitesi + Kral Suud Üniversitesi)",
  "97 bab · **7.345 hadis** · **517.131 jeton**; Buhârî klasörü elle denetlenmiş \"gold standard\"; "
  "**isnâd ve matn ayrı sütunlarda**. Künye: Altammami, Atwell & Alsalka, *IJASAT* / IMAN 2019. "
  "K-121'de indirildi ve `04 dil` testi yeniden koşuldu: **manşet üretildi** (%27, z = −46,8), "
  "**ama isnâd çıkarılınca %7'ye ve z = −14,3'e düşüyor** — 54/150 özellik Kur'an'da ölü",
  None, "04", "açık erişim depo"),

 # --- B · 11c YENI AHIT VE PATRISTIK (simetri testinin IKINCI yarisi) ---
 ("**SBLGNT / MorphGNT** — Tauber, J. K., ed. (2017), *MorphGNT: SBLGNT Edition* sür. 6.12, "
  "DOI `10.5281/zenodo.376200`; metin: Holmes (ed.), *The Greek New Testament: SBL Edition* (2010)",
  "analiz edilen bütün lokusların Yunanca metni doğrudan dosyadan; **Luka 17:36 SBLGNT'de YOK** "
  "(`63-Lk.txt`: …33 34 35 37) — bir web sorgusu \"içeriyor\" demişti, birincil dosya düzeltti",
  None, "11", "github.com/morphgnt/sblgnt · CC BY-SA 3.0"),
 ("**Khrysostomos, *In ep. ad Hebraeos*, Hom. XXII**",
  "İbr. 11:3'ü yoktan yaratma olarak okur; \"atom\" okumasının karşısında", None, "11", "NPNF çevirisi"),
 ("**Basileios, *Hexaemeron* I.2**",
  "atomculuğu adıyla ve açıkça reddediyor", None, "11", "NPNF çevirisi"),
 ("**Origenes, *De Principiis* II.1.4**",
  "madde tartışması dört nitelik ve ὕλη üzerinden; Aristotelesçi-Stoacı fizik", None, "11", "ANF çevirisi"),
 ("**Augustinus, *De civitate Dei* XX.16 ve XX.18**",
  "\"gökler\" = yerin atmosferi; στοιχεῖα = dört-unsur nitelikleri", None, "11",
  "augustinus.it (NBA, PL 34 esaslı)"),
 ("**Filon, *De opificio mundi* 16-25**",
  "mimar analojisi §§17-20; νοητὸς κόσμος §§24-25 (künye biçimi K-026'da düzeltildi)",
  None, "11", "Yonge çevirisi"),

 # --- C · 11d DONEM TARAMASI (46 birincil baglanti) ---
 ("**Batlamyus yıldız kataloğu · Hipparkhos kataloğu**",
  "katalog künyeleri ve sayımları; \"yıldızlar sayılamaz\" iddiasının dönem karşılığı",
  None, "11", "Michigan Early Astronomy"),
 ("**Arşimet, *Kum Hesabı (Arenarius)***",
  "antik dünyada çok büyük sayı kavrayışı mevcut", None, "11", "Weber State dijital nüshası"),
 ("**Ksenophanes fragmanları**",
  "yerin desteksizliği tartışmasının erken tanığı", None, "11", "Vermont derlemesi + SEP"),
 ("**Süleyman'ın Hikmeti 7:17-21**",
  "Helenistik Yahudi doğa bilgisi", None, "11", "biblia.com"),
 ("**Julius Africanus, *Extant Fragments***",
  "çarmıh karanlığı tartışmasının antik tanığı", None, "11", "CCEL, ANF VI"),
 ("**Herodot 2.104 · Ebers Papirüsü · Aten'e Büyük İlahi**",
  "Mısır ayağı: sünnet, tıp, güneş ilahisi", None, "11", "dijital nüshalar"),
 ("**Noegel, \"Sex, Sticks, and the Trickster in Gen. 30:31-43\", *JANES* (1997)** · "
  "**Megahed, *Anthropologie* (2011)**",
  "Yar. 30 çubuk pasajı ve Mısır sünneti için birincil literatür", None, "11", "açık erişim PDF"),
 ("**Hippokratik külliyat, *Airs Waters Places***",
  "El Kitabı §4'ün istediği dönem taramasının Yunan tıp ayağı", None, "11",
  "Internet Classics Archive"),

 # --- D · 11-EK / 11b'nin K-117 satirinin DISINDA kalani ---
 ("**Targum Onkelos**", "ilgili ayet lokusları; Aramîce tanık", None, "11", "sefaria.org"),
 ("**Saadia Gaon**",
  "Yar. 17:12 (kullanılan tek yer). **Sınır kayıtlı:** Sefaria'da yalnız Tora şerhleri var; "
  "Eyüp/İşaya'da Saadia görüşü verilmedi, rakia sözleri yalnız İbn Ezra'nın aktarımıyla biliniyor",
  None, "11", "sefaria.org"),
 ("**Menahem ben Saruq, *Maḥberet***",
  "Resh harfi bölümü çekildi; `רקע` maddesine ulaşılamadı, eksik açıkça beyan edildi",
  None, "11", "sefaria.org"),
 ("**İbranice sözlük hattı: BDB (1906) · Klein (1987) · Jastrow (1903) · HALOT · Gesenius**",
  "kök maddeleri; hepsi modern sözlük, `[MODERN SÖZLÜK — kanıt değeri yok]` etiketiyle kullanıldı",
  None, "11", "Sefaria sözlük API'si"),

 # --- E · 09'un `alaqa` sozluk hatti (arsivin VITRIN vakasinin anlam kilidi) ---
 ("**İbn Fâris, *Mekâyîsü'l-luga***",
  "`ع ل ق` maddesi: kök \"yüksek bir şeye asılmak\"; `ʿalaq` = donmuş kan (*ed-demü'l-câmid*)",
  None, "09", "dijital sözlük hattı"),
 ("**er-Râgıb el-İsfahânî, *el-Müfredât***",
  "`ع ل ق` maddesi: \"çocuğun kendisinden olduğu ʿalaqa = donmuş kan\"", None, "09",
  "dijital sözlük hattı"),
 ("**Fayyûmî, *el-Misbâhu'l-münîr***",
  "`ع ل ق` maddesi; Bucaille'in \"çeviri hatası\" iddiasının karşısındaki dördüncü tanık",
  None, "09", "dijital sözlük hattı"),
 ("**Zemahşerî, *el-Keşşâf* ve *Esâsü'l-Belâga***",
  "86:7 · 21:30 · 57:25 üzerine kayıtlar + `م ر ج` maddesi. 86:7'de "
  "\"el-ʿazm ve'l-ʿasab erkekten\" — **Niddah 31a ile birebir örtüşüyor**",
  None, "09", "tafsir.app · sözlük hattı"),
 ("**Aristoteles, *Generation of Animals* II.6**",
  "**sıra ters:** ette en saf malzeme, kemik/sinir \"en son biçimlenir\" — 23:14'ün sırası "
  "Aristoteles'ten gelmiyor",
  None, "09", "dijital nüsha"),
 ("**Görke, Motzki & Schoeler, \"First-Century Sources for the Life of Muḥammad? A Debate\", "
  "*Der Islam* 89/2 (2012)**",
  "tamamı; ʿUrve rivayetleri (hicret · ilk vahiy · İfk · Hudeybiye) + yöntem bölümü. "
  "**Kalemin lokusunu hiç konuşmuyor**, ama *\"anlatıların birçoğu Kur'an metninin yorumu, "
  "bağımsız kaynak değil\"* (s. 3) hükmü kalemi sîreden savunmayı **döngüsel** kılıyor",
  None, "07", "Edinburgh kurumsal deposu (yeşil açık erişim)"),
]

# ---------------------------------------------------------------------------
# ACIK KUNYELER  (K-117)
#
# OKUMA yalniz OKUNANI listeler. Ama bir bolumun kaynak sayfasi okunmayani da
# gostermek zorunda — arsivin kurali bu (El Kitabi §3: "okunamayan her kaynak
# DOGRULANMADI etiketiyle deftere islenir ve sayisi yayimlanir").
#
# K-116'da 09'un elle yazilmis kunye listesi kaldirildi; icindeki TEK
# benzersiz bilgi bir ACIK kunyeydi (Ibn Sina). Uretici onu tasiyamiyordu.
# Simdi tasiyor.
#
# (kaynak, durum, neden acik, bolum, ilgili kalem | None)
# ---------------------------------------------------------------------------
ACIK = [
 ("İbn Sînâ, *el-Kânûn fi't-tıbb*, c. 2, s. 558", "okunmadı",
  "Arapça metin henüz açılmadı; ortaçağ tıp geleneğinin embriyoloji şemasını nasıl aktardığı",
  "09", "Embriyoloji donemde mevcut"),
 ("Hunayn b. İshâk, *Risâle*", "okunmadı",
  "Sergius'a atfedilen Galen çevirilerinin **sayısı** buradan geliyor; arşivin kullandığı rakam aracısızdı (İ-77, K-115)",
  "09", "Embriyoloji donemde mevcut"),
 ("Zellentin, \"Law in the Medinan Qurʾan\", in Sinai (ed.), *Unlocking the Medinan Qurʾan*, Brill 2022: 315-389", "okunmadı",
  "`Recasting` kaleminin (−0.10) birincil dayanağı; K-113'te hiç okunmadığı mekanik olarak tespit edildi (İ-75)",
  "03", "Recasting"),
 ("Witztum, Joseph (2011)", "künye eksik",
  "*Recasting* teriminin kaynağı; `12b` 564'te künye eksik olarak kayıtlı",
  "03", "Recasting"),
 ("Powers, \"Sinless, Sonless and Seal of Prophets\", *Arabica* 67/4 (2020): 333-408", "okunmadı",
  "`Uygun vahiy` kaleminin kalan kaynak-eleştirel ayağı; 76 s., Brill'de ücretli. "
  "DOI `10.1163/15700585-12341576`. **Görke ayağı K-122'de okundu** (İ-76)",
  "07", "Uygun vahiy"),
 ("Goudarzi, \"The Eucharist in the Qurʾan\", ICMR 34/2 (2023) — tam metin", "erişilemedi",
  "Yayıncı, kurum deposu, iki akademik ağ ve bir açık erişim tarayıcısı denendi; açık erişim kopya yok",
  "03", None),
 ("Sinai, bir cildin 10. bölümü (365-402)", "erişilemedi",
  "Yalnız yazardan istenebiliyor", "03", None),
 ("Stefanidis, \"The Qur'an Made Linear\", JQS (2008)", "erişilemedi",
  "Üç akademik uç aynı gün hız sınırı verdi; **dolanılmadı**", "04", None),

 # --- I-69 taramasindan (K-118) ---
 ("Origenes, *Comm. in Matthaeum Series* 134 (GCS 38) · Metzger, *A Textual Commentary* · "
  "Khrysostomos PG sütunları (PG 63 · PG 58)", "erişilemedi",
  "`11c` analizine **dâhil edilmedi**; dosyanın kendi [DOĞRULANMADI] listesinde açık",
  "11", None),
 ("Yonah ibn Cenah, *Kitāb al-Uṣūl* · Radak, *Sefer HaShorashim* "
  "(`חוג` `בלם` `נבך` `עדן` `גרע` maddeleri)", "erişilemedi",
  "Sefaria'da yok ya da kısmî; **hiçbir görüş bu iki eserden kullanılmadı**",
  "11", None),
]

