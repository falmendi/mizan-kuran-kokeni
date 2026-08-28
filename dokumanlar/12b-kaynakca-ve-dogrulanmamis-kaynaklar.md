---
title: "12b · Kaynakça ve Doğrulanmamış Kaynaklar Listesi"
proje: kuran-analizi
bolum: "12"
tur: kaynakca
durum: hazir
tags: [kaynakca, dogrulama]
aliases: ["kaynakça"]
frontmatter-karari: K-063
---

# 12b · Kaynakça ve Doğrulanmamış Kaynaklar Listesi
**Derleme tarihi:** 2026-08-25
**Yöntem:** 22 proje dosyasından mekanik derleme. **Hiçbir künye tamamlanmadı, düzeltilmedi veya eklenmedi.** Eksik künyeler `[künye eksik]` diye işaretli.

---

## 0 · KULLANIM NOTU

> **Kardeş dosya.** Bu dosya neyin **anıldığını** gösterir. Neyin **okunduğunu** (hangi kaynağın hangi yeri, nasıl erişilerek, hangi kararda) `12d-okuma-kaydi.md` gösterir. Bir künyenin arkasında birinci elden metin olup olmadığını oradan kontrol edin.

**Dosya kısaltmaları** (izlenebilirlik için her kayıtta kullanılır):

| Kod | Dosya |
|---|---|
| `00a` | `00-cekirdek-instruction.md` |
| `00b` | `00-yontem-el-kitabi.md` |
| `01` | `01-ham-veri-metin-tarihi.md` |
| `01b` | `01b-grafiti-verisi-imbert.md` |
| `01c` | `01c-imbert-2000-kuran-grafiti.md` |
| `03` | `03-05-11-icerik-paralelligi.md` |
| `03EK` | `03-05-11-EK-dye-birincil.md` |
| `03b` | `03b-almanca-fransizca-tarama.md` |
| `03c` | `03c-kirmizi-takim.md` |
| `04` | `04-sayisal-on-kayit.md` |
| `04b` | `04b-dilsel-yapi.md` |
| `06/07` | `06-07-biyografik-imkanlar.md` |
| `08/10` | `08-10-sentez.md` |
| `08ÖN` | `08-ON-model-durumu.md` |
| `09` | `09-bilimsel-temalar-embriyoloji.md` |
| `11` | `11-simetri-kontrolu-sentez.md` |
| `11EK` | `11-EK-tanah-simetri-kontrolu.md` |
| `11b` | `11b-tanah-karsi-yon-ayetler.md` |
| `11c` | `11c-yeni-ahit-simetri.md` |
| `11d` | `11d-donem-taramasi.md` |
| `11e` | `11e-tesei-kathisma.md` |
| `12` | `12-arsiv-karar-kaydi.md` |

**Kapsam kaydı:** Derleme yalnızca yukarıdaki 22 dosyayı tarar. Projedeki `04c-sayisal-betikler.md` ve `DEVIR-NOTU.md` kapsam dışıdır; ikisi de bu 22 dosyada bulunmayan bir künye içermiyor. Tek istisna: **Tanzil** korpusu yalnızca `DEVIR-NOTU.md`'de geçiyor, 22 dosyanın hiçbirinde yok — bu yüzden kaynakçaya **alınmadı** (bkz. Bölüm C, tutarsızlık #12).

**Kategori kararı:** Antik/Geç Antik birincil metinler (Aristoteles, Galenos, Plinius, Homeros, *Enuma Eliş*, Talmud, Midraş…) 1. kategoride "birincil metinler" altında toplandı; 3. kategori projenin tanımı gereği **tefsir, şerh ve sözlük** türüyle sınırlı tutuldu. Bir eser tek kategoride görünür.

---

# BÖLÜM A — KAYNAKÇA

## 1 · BİRİNCİL METİNLER VE KORPUSLAR

### 1.1 · Kutsal metin baskıları ve dijital korpuslar

- **`arbml/ashaar`** — klasik Arap şiiri korpusu, 254.630 şiir, şair ve dönem etiketli · `04b` · Stilometride biçimsel kısıtlı çok-yazarlı kontrol korpusu. *Dosya notu: "dönem etiketleri kaynakta verilmiş; bağımsız doğrulanmadı."*
- **`biblicalhumanities/Nestle1904`** — Nestle 1904 Yunanca Yeni Ahit, morfolojili · `04` · Sayısal blokta dondurulmuş YA korpusu.
- **Buhârî** (Arapça kontrol korpusu; 222 blok) · `04b` · Stilometride çok-râvili nesir kontrol korpusu. **[künye eksik — baskı/edisyon belirtilmemiş]**
- **Buhârî 3208** (embriyoloji hadisi) · `09` · Kırk günlük evreler.
- **Buhârî 4788** (râvi Âişe) · `06/07`, `08ÖN` · "Uygun vahiy" itirazının gelenek-içi formülasyonu.
- **Halep Kodeksi** · `04` · Tanah için sürüm-hassasiyeti kontrolü olarak adı geçiyor. **[künye eksik]**
- **Hafs an-Âsım, harekeli Kur'an; `risan/quran-json` (6236 ayet, 114 sure)** · `04` · Sayısal blokta dondurulmuş Kur'an korpusu.
- **`mam.pkl`** (MAM / Halep türetilmiş korpus dosyası) · `08ÖN` §8 · Konteyner korpus dosyası olarak anılıyor. **[künye eksik]**
- **`openscriptures/morphhb`** — Westminster Leningrad Codex (39 kitap) · `04` · Sayısal blokta dondurulmuş Tanah korpusu.
- **SBLGNT / MorphGNT** — Tauber, J. K., ed. (2017), *MorphGNT: SBLGNT Edition*, sürüm 6.12 [veri kümesi], `github.com/morphgnt/sblgnt`, DOI `10.5281/zenodo.376200`. Yedi sütunlu biçim; **kolon 4 = noktalamalı basılı metin**. Altında yatan metin: **Holmes, M. W. (ed.), *The Greek New Testament: SBL Edition* (2010)**; morfolojik ayrıştırma **CC BY-SA 3.0**, SBLGNT metni kendi lisansıyla (`sblgnt.com/license/`) · `04`, `08ÖN`, `11c` · YA anlam kilidi analizinin birincil metin tabanı; ayrıca sürüm-hassasiyeti kontrolü. *(**K-124 DÜZELTMESİ:** bu satır yalnız geçici konteyner yolu `/home/claude/korpus/sblgnt/` diyordu — okur için erişilemez ve K-077'nin nötrleştirdiği sınıfın aynısı.)*
- **Septuaginta (LXX)** · `11EK`, `11b`, `11c`, `11d` · Eyüp 26:7, 38:16, 38:31; İşa 40:22; Yar 1:6; 2 Mak 7:28. *(`11c`'de "Elpenor bilingual LXX" kaydıyla.)*
- **Sefaria** (metin + sözlük API) · `03`, `03c`, `11EK`, `11b`, `11c` · İbranice/Aramice birincil metinlerin çekildiği kanal; Mişna Sanhedrin 4:5 nüsha karşılaştırması.
- **Targum Onkelos** · `11EK`, `11b` · Lev 17:11; Lev 11:6; Yar 1:6.
- **Targum Yonatan** · `11EK`, `11b` · İşa 40:22; Lev 11:6; 2 Kr 7:2.
- **Targum'a Eyüp** · `11EK` · Eyüp 26:7, 36:27, 38:16, 38:31.
- **Targum'a Vaiz** · `11EK` · Vaiz 1:6-7.
- **Textus Receptus / Bizans çoğunluk metni** · `04`, `11c` · Sürüm hassasiyeti; Lk 17:36, 2Pt 3:10, Lk 23:45 varyantları.
- **Vulgata** · `11b`, `11c` · Yar 1:6-8; İbr 11:3; 2Pt 3:10-12.
- **Warş kıraati** · `00b`, `04` · Sürüm-hassasiyeti kuralında adı geçiyor; korpus olarak kullanılmadı.
- **el-Buhtürî divanı** · `04b` · Tek-şairli kontrol korpusu. **[künye eksik]**

### 1.2 · Antik, Geç Antik ve rabbinik birincil metinler

- **Afrahat, *Demonstrations* 8:6** · `09` · Diriliş delili türü.
- **Afrahat, *Demonstrations* 14:33 ve 21:10** · `11e` · "Hârûn'un kızkardeşi" intertext'i (Sinai'ye göre zayıf).
- **Afrahat** (gıda yasakları *topos*'u) · `03EK` · Dye'ın 3. gerekçesi.
- **Ahikar** · `03` · Hâmân/kule motifi.
- **Anaksagoras · Demokritos · Leukippos** (Samanyolu ve atomculuk) · `11d` · Aristoteles *Meteorologica* I.8 üzerinden. **[künye eksik]**
- **Anaksimandros** (yak. MÖ 610-546) · `11EK`, `11`, `11d` · Desteksiz yer öncülü; tanıklık Aristoteles *De Caelo* 295b10 vd. ve Hippolytos *Ref.* I.6.3 (= DK 12 A 11) üzerinden.
- **Antakyalı Severus**, homili, Süryanice çevirisi (Kavvadas aracılığıyla) · `11e` · "Hârûn'un kızkardeşi" intertext'i. **[künye eksik]**
- **Antakyalı Theophilos, *Ad Autolycum* 1:8** · `09` · Diriliş delili türü.
- **Apocalypse of Abraham 1-8** · `03c` · Put kırma motifinin erken tanığı. *(Kesin tarihi `[DOĞRULANMADI]`.)*
- **Arapça Çocukluk İncili (AIG)** · `03` · Beşikte konuşma paralelliği — elendi; en eski yazma 1299.
- **Arkhimedes, *Psammites* (Kum Hesabı)**, Kral Gelon'a açılış · `11d` · "Sayısız" iddiasının antik reddi.
- **Aristoteles, *De Anima* I.2, 405b** · `11d` · Kritias: ruh = kan.
- **Aristoteles, *De Caelo* II.13, 295b10-16** (Stocks/Mueller çevirileri; Burnet *EGP* 3. bs. 1920, s. 80 aracılığıyla) · `11EK`, `11d` · Anaksimandros tanıklığı.
- **Aristoteles, *De Caelo* II.14, 297a-298a** · `11`, `11EK`, `11d` · Yerin küreselliği kanıtları; 400.000 stadia.
- **Aristoteles, *De Partibus Animalium* II.3** · `11EK` · Kanın merkeziliği.
- **Aristoteles, *Generation of Animals* II.6** · `09` · Et/kemik sırasının ters olması — Kur'an'ın Galenik çizgide olduğunun kontrolü.
- **Aristoteles, *Meteorologica* I.8** · `11d` · Samanyolu = yıldız ışığı.
- **Aristoteles, *Meteorologica* I.9 (346b)** (Webster çevirisi) · `11`, `11EK`, `11d` · Buharlaşma-yoğuşma çevrimi; "daire içinde akan nehir".
- **Augustinus, *De civitate Dei* XX.16 ve XX.18** · `11c` · 2Pt 3 şerhi; "gökler = atmosfer".
- **Augustinus, *De Genesi ad litteram* I.18.37 ve I.19.39** (augustinus.it / Nuova Biblioteca Agostiniana, PL 34 esaslı; tam Latince metin `11c`'de) · `11`, `11c` · Gelenek-içi itiraz zincirinin en güçlü halkası.
- **Barnaba Mektubu 15** · `11c` · "Bin yıllık kozmik hafta".
- **Basileios, *Hexaemeron* I.2 (ve I & III)** (NPNF çevirisi) · `11c` · Atomculuğun adıyla reddi.
- **Bereşit Rabba 4:2, 4:5** · `11b` · Rakia'nın katılığı ve kalınlığı.
- **Bereşit Rabba 5:3** · `11EK` · `נבכי ים` = "denizin yutuşları".
- **Bereşit Rabba 13:9, 13:10** · `11EK` · R. Eliezer / R. Yehoşua su döngüsü ihtilafı.
- **Bereşit Rabba 38:13** (400-450) · `03`, `03c` · İbrahim-putlar paralelliği; `03c`'ye göre kaynak değil geç tanık.
- **Bereşit Rabba 46:11** · `11EK` · Yar 17:12 halakhik ayrımlar.
- **Bereşit Rabba 73:10 / VaYetzei 73:10** · `11b`, `11d` · Maternal impression'ın insanlara genellenmesi.
- **Bamidbar Rabba, Nasso 9:34** · `11d` · Maternal impression.
- **Codex Zuqninensis, Vat. Syr. 162** (+ BL fragmanları), Sel. 1087 = MS 775-776; Harrak'a göre otograf · `11e` · Neṣḥānā'nın kısaltılmış versiyonunun erken maddî tanığı.
- **Diels/Marcovich edisyonu · Diels-Kranz (DK) numaralandırması** · `11d` · Presokratik künye sistemi. **[künye eksik]**
- **Doctrina Iacobi** · `00b` · Dış tanıklar başlangıç literatürü. **[künye eksik]**
- ***Enuma Eliş* IV** (Dalley çevirisi, s. 255) · `11d` · Katı gök: "yarısını göğü örtmek için koydu". *Satır numaraları `[DOĞRULANMADI]`.*
- **Epikuros, *Herodotos'a Mektup*** (§ 45 = D.L. X.45) · `11d` · Sonsuz evren / sayısız kosmos. `[DOĞRULANMADI]`
- **Empedokles, DK 31 B105** ("kalp çevresindeki kan") · `11d` · Kan-can özdeşliği. `[DOĞRULANMADI]`
- **Empedokles, DK 31 A81** (Aetius / ps.-Plutarkhos, *Placita* V.12 aracılığıyla) · `11d` · Maternal impression. *Bölüm numarası `[DOĞRULANMADI]`.*
- **Ermeni Lectionary** (ed. Renoux 1969: 354-357) · `11e` · Kathisma'nın en eski litürjik tanığı (417-439 Kudüs litürjisi).
- **Esarhaddon Ardıllık Antlaşması (VTE/EST), satır 528-533** · `11d` · Tesniye 28:23 ile "tunç gök + demir toprak" ikilisi.
- **Ebers Papirüsü (~MÖ 1550)** · `11d` · Kalp-merkezli damar sistemi.
- **Filon (Philon), *De opificio mundi* 16, 17, 19, 24** (Yonge çevirisi; `11d`'de künye düzeltmesi: mimar analojisi §§17-20, `νοητὸς κόσμος = λόγος θεοῦ` §§24-25, "*Opif.* 16-25" olarak künyelenmesi önerilir) · `11c`, `11d` · İbr 11:3'ün Platoncu arka planı; Yahudi-Helenistik köprü.
- **Galenos, *De Semine*** · `09` · Dört evreli embriyo şeması (Musallam 1983: 54 aracılığıyla).
- **Brock, Sebastian P., "Sergios of Reshʿayna (d. 536)"**, *Gorgias Encyclopedic Dictionary of the Syriac Heritage*, Beth Mardutho / Gorgias Press · `09`, `11d` · Galen'in Süryaniceye aktarımı; Hunayn b. İshâk'ın atfı ve *"yalnız birkaçı hayatta kaldı"* kaydı. **DOĞRULANDI (K-115).** ⚠ Arşivin altı yerde kullandığı **"26 tıp eseri"** rakamı bu maddede **YOK**; Hunayn *Risâle*'sine dayanıyor, arşiv aracı göstermiyordu → rakam **metinden çıkarıldı**, künye borcu **İ-77**. *(Bu iddia K-115'e kadar **künyesizdi** ve `09`'un en büyük kalemini (−0.30, A) taşıyordu.)*
- **Galenos, *De Lacy* CMG V 3,1 (1992), ss. 92-103** · `09`, `08/10` · "Kemik etten önce" cümlesi. **DOĞRULANDI (K-071)** — cmg.bbaw.de sayfa görüntülerinden birincil okuma: dört dönem *De sem.* I 9,2-10 (ss. 93+95); *"thus it caused flesh to grow on and around all the bones"* **I 10,13 (s. 101)**; ek I 10,16 (s. 103). Bölüm ataması I.9→I.10 düzeltildi.
- **Geminos, *Isagoge* (*Phainomena'ya Giriş*)** (Evans & Berggren aracılığıyla) · `11d` · MÖ 1. yy giriş düzeyi astronomi ders kitabı.
- **Gürcü Takvimi / Lectionary'si** (ed. Garitte 1958: 301-302; ayrıca Abel 1924, Capelle 1943, Garitte 1958: 23-27, Wilkinson 1977: 214-215) · `11e` · Kathisma bayramı; 8. yy'a kadar ekleme taşıdığı kaydı.
- **Herodotos, *Historiai* II.104** · `11d` · Sünnetin Mısır'dan öğrenildiğine dair doğrudan iletim beyanı.
- **Hippokrates külliyatı, *Havalar Sular Yerler* 8** · `11d` · Buharlaşma ve tuzun geride kalması.
- **Hippolytos, *Refutatio omnium haeresium* I.6.3** (= DK 12 A 11; ANF'de "Bölüm 5") · `11d` · Anaksimandros tanıklığı.
- **Homeros, *İlyada* 17.425** (`χάλκεον οὐρανὸν`); ayrıca 5.504 · `11d` · Tunç gök.
- **Homeros, *Odysseia* 3.2** · `11d` · Tunç gök.
- **Homeros, *Odysseia* 11.24-36, 11.90-97, 11.150-151** (Murray/Loeb) · `11d` · Kan = bilinç/hayat taşıyıcısı.
- **Homeros, *Odysseia* 15.325-329** (Murray/Loeb) · `11d` · Demir gök. *Yunanca ibare `[DOĞRULANMADI]`.*
- **Irenaeus, *Adversus Haereses* V.28.3** · `11c` · Altıncı bin yıl şeması.
- **İbn Mes'ûd kıraati** (`ʿaẓman wa-ʿaṣaban`, Taberî 23:14) · `09` · Niddah 31a ile örtüşme.
- **Iulius Africanus, *Chronographiae*, Fragman XVIII** (ANF c. 6; Synkellos aracılığıyla) · `11`, `11c`, `11d` · Fısıh dolunayında tutulmanın imkânsızlığı; "dönemin okuru fark eder miydi?" testinin ampirik dayanağı. *Fragman numarasının CSEL/GCS karşılığı `[DOĞRULANMADI]`.*
- **Iustinus** (gıda yasakları *topos*'u) · `03EK` · Dye'ın 3. gerekçesi. **[künye eksik]**
- **Jubilees 4:15** · `03` · Hârût-Mârût paralelliği.
- **Jubilees 12** (MÖ 2. yy) · `03`, `03c` · Put kırma motifinin erken tanığı.
- **KAR 307** (Mezopotamya kozmik coğrafya metni, yak. MÖ 700) · `11d` · Üç gök, taştan.
- **Kahire Genizası** (Mişna Sanhedrin 4:5 evrensel okuma) · `03` · C2 kalemi. `[DOĞRULANMADI — `03c`]`
- **Kleomedes, *Caelestia* / *Κυκλικὴ θεωρία μετεώρων*** · `11d` · Eratosthenes ölçümünün tek anlatısı; tarihi tartışmalı (Heath: MÖ 1. yy; Neugebauer: MS ~370). *Kitap/bölüm künyesi ve 250.000 vs 252.000 stadia farkı `[DOĞRULANMADI]`.*
- **Kohelet Rabba 1:7** · `11EK` · Tannaitik su döngüsü ihtilafı.
- **Ksenophanes, DK 21 B30** (bazı edisyonlarda fr. 11, Fairbanks/Burnet) · `11d` · Denizin nehirlerin kaynağı olması.
- **Khrysostomos, *In ep. ad Hebraeos*, Hom. XXII** (NPNF) · `11c` · İbr 11:3 = *ex nihilo*.
- **Khrysostomos, *In Matthaeum*, Hom. LXXXVIII** (NPNF) · `11c` · Karanlık tutulma değil.
- **Khrysostomos, *In 1 Cor.*, Hom. XLI** (NPNF) · `11c` · Tohum metaforunun biyolojik olmadığının kabulü.
- **Liber Requiei** (Etiyopyaca) · `11e` · Shoemaker'ın hurma mucizesi için başvurduğu metin. **[künye eksik]**
- **Lucretius, *De Rerum Natura* I.295-301** · `11d` · `corpora caeca` — görünmeyen bedenler.
- **Menahem ben Saruq, *Mahberet*** — Bet 29 (בך), Bet 33 (בלם), Gimel 66 (גרע), Het 7, Het 9 (חג), Kaf 41 (כסל), Ayin 12 (עדן), Tsadi 51 (צפן) · `11EK` · En erken İbranice sözlük; protokolün en keskin eleyicisi. *`רקע` maddesi `[DOĞRULANMADI]` (`11b`).*
- **Midraş Sehel Tov** · `11EK` · Yar 17:12 halakhik ayrımlar.
- **Mişna Hullin 3:6** · `11b` · Kuş alâmetlerinin hahamlarca türetilmiş olması.
- **Mişna Nidda 5:2** (Sefaria API ile doğrulandı) · `11c` · Hardal tanesi = asgari ölçü birimi.
- **Mişna Sanhedrin 4:5** (~200) · `03`, `03c` · Mâide 32 paralelliği; `03c`: vokalize (Torat Emet) metin partikülarist.
- **MUL.APIN** (derleme yak. MÖ 1000; en eski kopya MÖ 686) · `11d` · 66 yıldız; Anu/Enlil/Ea yolları.
- **Münih 95 (1342)** (Mişna Sanhedrin 4:5 evrensel okuma) · `03` · C2 kalemi. `[DOĞRULANMADI — `03c`]`
- **Origenes, *De Principiis* II.1.4** (ANF) · `11c` · Dört nitelik / ὕλη fiziği.
- **Origenes, *De Principiis* IV.3.1** (~230) · `11`, `11c` · Kasıtlı lafzî imkânsızlıklar; Mt 4:8.
- **Origenes, *Commentarium in Matthaeum Series* 134** (GCS 38) · `11c`, `11d` · Tutulma sorunu. `[DOĞRULANMADI — erişilemedi]`
- **P.Hamb.Graec. 1011** (4-5. yy Yunanca papirüs) · `03`, `03c` · IGT'nin serçe epizodunun İslam öncesi maddî tanığı (Berkes & Nocchi Macedo 2024 aracılığıyla).
- **Peşitta · Vetus Latina · Kıptîce** okumaları · `11c` · İbr 11:3 ve 2Pt 3:10 için aranmış. `[DOĞRULANMADI]`
- **Piacenza Hacısı** (~570) · `11e` · Kathisma'da pınar mucizesi; hurmayı anmıyor.
- **Pirke de-Rabbi Eliezer (PRE)** · `03` · Karga paralelliği — elendi; 8. yy (Zunz), İsmail'in eşleri "Ayşe" ve "Fâtıma".
- **Plinius, *Naturalis Historia* II § 5 · 2.53 · 2.56 · 2.95 · VII.12 · VIII.126** (Rackham çevirisi) · `11`, `11d` · Küresel yer; tutulma korkusunun sona ermesi; **tutulmanın yalnızca kavuşumda olması (2.56)**; Hipparkhos'un yıldız sayımı; maternal impression.
- **Platon, *Phaidon* 108e-109a / 108e-110b** · `11d` · Küresel yer. `[DOĞRULANMADI — birincil metin açılamadı]`
- **Protevangelium Jacobi** (2. yy; 5-6. yy Süryanice) · `03` · Meryem-mabet-kura paralelliği.
- **Pseudo-Philo** (MS 1-2. yy) · `03`, `03c` · Put kırma motifinin erken tanığı.
- **Psödo-Matta İncili** · `11e` · Q 19:23-26 ile paralellik; Latince, Batı Avrupa dolaşımı → doğrudan kaynak olamaz.
- **Ptolemaios, *Almagest* I.4 · I.5 · I.6** (Taliaferro çevirisi) ve **VII.5–VIII.1** · `11`, `11d` · Küresel/merkezî yer; 1025 yıldız.
- **Qumran: 4Q208 · 4Q209-211** (1 Enoch 72-82, Astronomi Kitabı) · `11d` · Babil 2:1 gündüz oranı — iletimin fiziksel imzası. (NYU ISAW, *Ancient Jewish Sciences* bl. 7 aracılığıyla.)
- **Rīʿ el-Zallāle yazıtı** (Tâif-Mekke yolu) · `03` · `brk-[k]m rb-nʾ` — tektanrıcılık (Al-Jallad & Sidky).
- **Rigveda** (1.028 ilahi / 10.600 mısra; on bir *pāṭha*) · `06/07` · Sözlü sabitlik modeli.
- **Sarug'lu Yakub (ö. 521)** · `03`, `03EK` · Ashâb-ı Kehf *memrā*'sı; Süryani üslup katmanı.
- **Sarug'lu Yakub'a atfedilen *mīmrō* (Alexanderlied)** · `11e` · `yammā saryā` — "kokuşmuş deniz". *En eski yazmasının 9. yy olduğu `[DOĞRULANMADI]`.*
- **Sefer HaRazim** · `03` · Yedi kat gök koinesi.
- **Soranos, *Gynaecia* I.39** (Temkin çevirisi) · `11`, `11d` · At yetiştiricilerinin çiftleşme sırasında model koyması — Yar 30:37-39'un birebir eşleniği. *Kitap/bölüm numarası `[DOĞRULANMADI]`.*
- **Süleyman'ın Hikmeti 7:17-21** (RSV) · `11d` · Helenistik bilim müfredatının Yahudi metnine girişi.
- **Şemhazai Midraşı** · `03` · Hârût-Mârût; Müslüman anlatısından sonra.
- **Talmud, Bava Batra 25b** · `11EK` · Vaiz 1:6 = güneş.
- **Talmud, Bava Metzia 84a** · `11d` · Maternal impression.
- **Talmud, Avoda Zara 24a** · `11d` · Kızıl inek / "kırmızı kap" protokolü.
- **Talmud, Bekhorot 7b** · `11b` · "Yarasa yumurtladığı hâlde emzirir" — gelenek düzeyinde olgusal hata.
- **Talmud, Berakhot 31a** · `11c` · `טִיפַּת דָּם כְּחַרְדָּל`.
- **Talmud, Berakhot 58b** · `11EK` · Kimah/Kesil = sıcak-soğuk düzenlemesi.
- **Talmud, Hagiga 12b** · `03`, `11b` · Yedi kat gök; `מְכוֹן` katındaki kar ve dolu depoları.
- **Talmud, Hullin 59a** · `11b` · `שָׁפָן` ve `אַרְנֶבֶת`'in geviş getiren sayılması.
- **Talmud, Hullin 89a** · `11EK` · `בלימה` = "hiç" okumasının Talmudik tanığı.
- **Talmud, Hullin 117b · Keritot 4b · Menahot 93b** · `11EK` · Lev 17:11'in kurban hukuku çerçevesi.
- **Talmud, Megilla 9b** · `11b` · Ptolemaios/Lagos olayı — `ארנבת` = tavşan kimliğinin bağımsız sabitlenmesi.
- **Talmud, Nidda 5a** · `11c` · `טִפַּת דָּם כְּחַרְדָּל`.
- **Talmud, Nidda 31a** · `09` · Baba = kemik + sinir, anne = et + kan.
- **Talmud, Nidda 31b** · `11EK` · Sekizinci gün gerekçesi (R. Şimon b. Yohai).
- **Talmud, Pesahim 94b** · `11b` · Rakia'nın kalınlığı; **Rabbi'nin "onların sözleri daha doğru görünüyor" kabulü**. *Rambam'ın `ונצחו חכמי אומות העולם` lafzı `[DOĞRULANMADI]`.*
- **Talmud, Taanit 9b** · `11EK`, `11b` · "Yukarı sular" modeli.
- **Talmud, Yevamot 69b** · `09` · İlk kırk gün "su".
- **Talmud Yeruşalmi** (Mişna Sanhedrin 4:5 evrensel okuma, ~400) · `03` · C2 kalemi. `[DOĞRULANMADI — `03c`]`
- **Talmud Yeruşalmi, Şeviit 4:8** · `11EK` · `יגרע` = su sızdırma.
- **Tanhuma** · `03` · Karga paralelliğinde kalan tek aday; tarihi tartışmalı (Bregman 6-7. yy / Townsend 9. yy).
- **Targum Şeni** · `03` · Sebe Melikesi paralelliği — askıda; tarihleme 4-11. yy arasında çözülmemiş.
- **Tbilisi (Tiflis) A-144, *Yeremya Kıraati*** · `03`, `03b`, `11e` · Dye'ın "Hârûn'un kızkardeşi" delili. *Kendi tarihlemesi `[DOĞRULANMADI]`.*
- **Theophrastos** (su döngüsü) · `11d` · `[DOĞRULANMADI — doğrulanabilir künye bulunamadı; "bu atıf kullanılmamalı"]`
- **Thomas Çocukluk İncili (IGT)** (~150-175; 6. yy Süryanice yazma) · `03`, `03c` · Çamurdan kuş paralelliği.
- **Vayikra Rabba 1:4** · `03` · Firestone'un ʿEzer = Terah önerisinin dayanağı.
- **Vayikra Rabba 27:10** · `11EK` · Sekizinci gün = kurbansal analoji.
- **Vita Adae et Evae** · `03EK` · Meleklerin secdesi motifinin kökeni.
- **Zuhruf 88-89 · Bakara 137 · Bakara 255 · Şuarâ 47-48 · Hûd 47 · Tevbe 33 · Kâf 41** grafiti alıntıları · `01c` · Imbert'in külliyatındaki ayet dökümü.

---

## 2 · EL YAZMALARI, RADYOKARBON VE EPİGRAFİ

- **al-Muthallath grafitisi (Yanbu' yakını), 23/643** · `01b` · En eski tarihli iki grafitiden biri; dinî referans içermiyor (REMMM §6-7).
- **al-Murakkab (Necran yakını)** — 47 grafiti; 59/678 tarihli grafiti; 'Ömer b. el-Hattâb imzası; en eski insan tasvirleri · `01b` · CRAI 2013: 667, 673.
- **Badâ (Kuzeybatı Arabistan)** — 210 grafiti; besmele tamamen yok (Kilâbî 1995) · `01b` · REMMM 2011 §10.
- **Birmingham, Mingana 1572a** — 1465±21 BP → 568-645 CE (%95,4), Oxford ORAU 2015; Sure 18-20; içerik dökümü Q 18:17-31 · 19:91-98 · 20:1-40 · `00a`, `01`, `03`, `03c` · Kaynak: **Univ. of Birmingham resmî açıklama, 22.07.2015**.
- **BL Add. 14,643** (istinsah 724) — Thomas the Presbyter · `01` · Muhammed'e ilk gayrimüslim atıf. (Palmer 1993; Hoyland 1997 aracılığıyla.)
- **BnF Arabe 328(c)** — Birmingham'la aynı mushafa ait 16 yaprak; C14'lenmemiş · `01` · Literatürdeki en dikkat çekici boşluk (Açık iş İ-02).
- **Cebel Usays · el-Harrâna (92/710) · Wadi Ghadaf · Tulūl al-Asqāf** — Suriye/Ürdün grafitileri · `01c` · Kur'an alıntılarının Emevî merkezine yakınlığı; Bakara 137'nin noktasız yazımı.
- **Cebel Useys 528 · Zebed 512 · Harran 568 · Necran 469, 513** — tarihli Arapça yazıtlar · `06/07` · Okuryazarlık taban verisi. **[künye eksik — yayın künyeleri verilmemiş]**
- **Hammat Gader kitabesi, 42 h. · Tâif kitabesi, 58 h.** (Muâviye) · `01` · Kur'an alıntısı ve Muhammed zikri yok; Hammat Gader haçla başlıyor (Johns 2003: 419).
- **Kathisma Kilisesi kazıları** — Tabaka I-V; Mozaik 54 (L54) hurma ağacı, Tabaka IV (Emevî, 8. yy); güney kapısı *miḥrāb* nişi · `11e` · Avner, IAA Reports 69 (2022).
- **Kubbetü's-Sahra kitabeleri, 72 h./691-92** · `00a`, `01`, `01b` · Q 64:1+57:2 birleştirilmiş; Q 7:156 şahıs değişimi; Kur'anî olmayan şefaat formülü.
- **Medine Sahifesi** · `06/07` · Watt, Serjeant, Lecker otantik sayıyor; Crone: "moloz yığını içinde sağlam bir kaya parçası". **[künye eksik]**
- **Nevo külliyatı / Negev** — 435 grafiti; besmele %27; Muhammed zikri 17/435; Nevo MA4339 (160/776, Kâf 41) · `01b`, `01c` · Nevo 1993.
- **Parisino-petropolitanus** · `03` · Sure 19 taşımıyor. **[künye eksik]**
- **PERF 558 (22 h.)** — iki dilli makbuz, noktalama izleri · `01` · Grohmann 1932/1952; Jones, *Islamic Culture* 72/4 (1998).
- **Qārat Nīṣa (Dûmat al-Jandal yakını)** — birkaç yüz metin; %98 dinî; sıfır Kur'an ayeti; tek tarih 121 h.; adların ~%25'i Yahudi-Hıristiyan tınılı · `01b` · CRAI 2013: 671, 673.
- **Ṣanʿāʾ 1 (palimpsest) alt metni** — C14: 578-669 CE (%95), 614-656 (%68), 646 öncesi %75,1 (Arizona AMS); folyo 22A-23B Sure 19:1-~74; sure dizisi 11, 8, 9, 19; dokuz varyant · `01`, `03`, `03c`, `08/10`, `12` · Sadeghi & Bergmann 2010; Sadeghi & Goudarzi 2012, Tablo 3 (ss. 37-39), edisyon ss. 62-68.
- **Ṣanʿāʾ C-1** — Uthmânî geleneğe ait değil; üst metin radyokarbonla tarihlenmemiş · `01`, `08ÖN` · Sadeghi & Goudarzi 2012.
- **el-Maktaba eş-Şarkıyye'deki 40 folyo** — alt metni yayımlanmamış · `12` · Açık iş İ-15.
- **Thesaurus d'Épigraphie Arabe (2009)** · `01b` · 1-200 h. arası 677 tarihli metin; besmele ≤52 (%8); Muhammed zikri 64/677 (%9,5).
- **Tübingen Ma VI 165** — 649-675 CE (%95,4), ETH Zürich; Q 19:1-63 taşıyan diğer tek erken nüsha · `01`, `03` · Kaynak: **Univ. Tübingen resmî duyuru, 10.11.2014**.
- **Zuhayr kitabesi, 24 h./644-45** — en eski tarihli İslamî kitabe; Kur'an alıntısı içermiyor; besmelesi hizasız · `01`, `01b` · Ghabban & Hoyland, *AAE* 19/2 (2008): 210-237.
- **Sikke ve papirüs serisi:** "Muhammad rasūl Allāh" ilk kez 66-69 h. (Bîşâpûr); Kur'an ayetleri sikkede ilk kez 77-79 h. (Q 9:33, Sure 112); 71-72 h.'de üç bölgesel şehâdet biçimi; Mısır mezar taşı 71/691 · `01`, `01b` · Heidemann 2010; Bacharach & Anwar 2012; Imbert REMMM 2011 §21.

---

## 3 · MODERN-ÖNCESİ TEFSİR, ŞERH VE SÖZLÜKLER

### 3.1 · İslamî gelenek

- **Beğavî** · `09` · 51:47 `mūsiʿūn` = kudret/güç. **[künye eksik]**
- **Câhiz, *Nazmü'l-Kur'ân*** — kayıp · `04b` · İ'câz doktrininin doğuş anının tanıksızlığı.
- **Celâleyn** · `09` · `ʿalaqa` = donmuş kan. **[künye eksik]**
- **Ebû Hayyân** · `09` · `ʿalaqa` = donmuş kan. **[künye eksik]**
- **Ebû Müslim el-İsfahânî** · `04b` · *Sarfe* savunucusu. **[künye eksik]**
- **el-Bâcî (ö. 474/1081)** · `06/07` · *Ümmî* konusunda aykırı görüş: Q 29:47-48 vahiy öncesini anlatır.
- **el-Fayyûmî, *el-Mısbâhu'l-Münîr*** · `09` · `ʿalaqa` = kalın donmuş kan; `muḍgha` = çiğnenen miktar; `nuṭfa`.
- **el-Hâzin** · `06/07` · Ümmîlik "en büyük mucizelerden biri". **[künye eksik]**
- **el-Vâsıtî (ö. 306/918)** — eser mevcut değil · `04b` · *İ'câz* teriminin başlıkta ilk kullanımı.
- **er-Râgıb el-İsfahânî, *el-Müfredât*** · `09` · `ʿalaqa` = donmuş kan.
- **er-Rummânî (ö. 384/994)** · `04b` · Günümüze ulaşan ilk sistematik i'câz eseri; yedi vecihten üçüncüsü *sarfe*.
- **Ferrâ** · `04b`, `09` · Hicaz'a nispet edilen dil durumları; `mūsiʿūn` için aranacak otoritelerden. **[künye eksik]**
- **Gazâlî** · `06/07` · Ümmîlik "en büyük mucizelerden biri". **[künye eksik]**
- **Halîl b. Ahmed (başlatan) & el-Leys b. el-Muzaffer (tamamlayan), *Kitâbü'l-Ayn*** · `00b`, `06/07`, `09` · En eski Arapça sözlük; **yazarlık sorunu:** Schoeler, *The Oral and the Written in Early Islam*, böl. 6 (K-043/K-048); `er-recʿ` = yağmurun kendisi. *Ölüm tarihi **bizim tutarsızlığımız değil — kaynaklar ayrışıyor** (K-023): Wikipedia künyesi "786 or 791", Britannica "c. 791", Wikidata "786". Kullanım **"ö. 170/786 veya 175/791"** biçimine getirildi; beş yıllık fark gerekçeyi etkilemiyor (kalem sözlüğün modern-öncesi olmasına dayanıyor, iki tarih de 8. yy). `ummī` maddesi `[DOĞRULANMADI — elde edilemedi]`.*
- **Hasan-ı Basrî** (Zemahşerî'de) · `09` · 57:25 `anzalnā l-ḥadīd` = "yarattık".
- **İbn Abbâs** · `01`(*), `09` · 2:78 yorumu (Taberî'nin reddettiği); 18:86 kıraat ihtilafı; 19:24 `malak` kıraati. **[künye eksik]**
- **İbn Fâris, *Mekâyîsü'l-Luga*** · `09` · `ʿalaqa` kökü: "yüksek bir şeye asılmak"; *el-ʿalak* = donmuş kan.
- **İbn Kesîr** · `09` · 51:47; 55:19-20 (`barzah` = kara); 65:12 "yedi iklim" uzlaştırmasının reddi. **[künye eksik]**
- **İbn Manzûr (ö. 711/1311), *Lisânü'l-Arab*** · `00a`(*), `00b`, `06/07`, `09` · *Ümmî* = yazmayan (Zeccâc nakli); `ʿalaqa` = donmuş kalın kan; `mūsiʿūn` maddesi.
- **İbn Zeyd** · `09` · 55:19-20 `barzah` = kara. **[künye eksik]**
- **Kaffâl (ö. 365/976)** · `09` · 18:86 için rasyonalist "görsel izlenim" savunusu; yerin küreselliği.
- **Kaʿb el-Ahbâr** · `09` · 18:86'da hakem; "Tevrat'ta kara/siyah balçıkta batıyor".
- **Ḳatâde b. Diâme (ö. 117/735)** · `09`, `11`, `11c` · 67:5'te i'câz-ı ilmî yöntemine karşı en erken gelenek-içi yasak; 55:19-20 `barzah` = "bu ada, bu kuru toprak".
- **Kurtubî** · `00b`(*), `09` · 22:5 `ʿalaqa`; 21:33 `falak` = Batlamyus'un dokuz feleği; 86:11 `recʿ`; 18:86'da Kaʿb ve Kaffâl nakilleri; 41:11 `dukhān` = "suyun nefesi". **[künye eksik]**
- **Mukātil (Muqātil)** · `03b`, `06/07` · Q 16:103 informant isimleri; Zeyneb kıssasını Davud–Bat-Şeva'ya bağlaması.
- **Nazzâm** · `04b` · *Sarfe* savunucusu. **[künye eksik]**
- **Râzî (ö. 606/1210), *Mefâtîhu'l-Gayb*** · `00b`(*), `04b`, `06/07`, `09`, `11` · 7:157 *ümmî*; 23:14 `ʿalaqa`; 86:7'de "mülhidlerin itirazı" ve ansefalo-miyelojenik cevap; 21:30 `ratq/fatq`; **21:32-34 tam metin okundu (K-071; tafsir.app slug `alrazi`)** — rasat/felsefe/hey'e atıfları birincil.
- **Şerîf el-Murtazâ** · `04b`, `06/07` · *Sarfe*'yi münhasıran savunuyor; 80:1'de kaşlarını çatanın Benî Ümeyye mensubu olduğu görüşü. **[künye eksik]**
- **Tabâtabâî** · `06/07` · 80:1 fail tartışması. **[künye eksik]**
- **Taberî (ö. 310/923), *Câmiʿu'l-Beyân*** · `00b`(*), `06/07`, `09`, `11` · 2:78 *ümmî*; 23:14 · 96:2 · 75:38 `ʿalaqa`; 86:7 `tarāʾib`; 21:30 yağmur-bitki tercihi; 55:19-20 göğün denizi; 18:86 Kaʿb nakli; 78:7 dağlar.
- **Timotheos I** · `04b` · "Muhammed mucize göstermedi" — i'câz doktrininin doğuş nedenlerinden. **[künye eksik]**
- **Yahyā b. Sallām** · `03b` · Q 16:103 informant isimleri (Gilliot aracılığıyla). **[künye eksik]**
- **Zeccâc** · `06/07`, `09` · *Ümmî* = ümmetin hilkati üzere kalmış (Lisân'da); `mūsiʿūn` için aranacak otoritelerden. **[künye eksik]**
- **Zemahşerî, *el-Keşşâf*** · `00b`(*), `09` · 86:7 "kemik ve sinir erkekten"; 57:25 Hasan-ı Basrî nakli; 21:30 "her canlıyı sudan"; `ṣulb` maddesi (Lane aracılığıyla).

*(*) Yalnızca yöntem/kaynak politikası bağlamında adı geçiyor; o dosyada içerik alıntısı yok.*

### 3.2 · Yahudi geleneği

- **Abarbanel (ö. 1508)** · `11b` · Yeşu 10:12-13 lafzî okuma. **[künye eksik]**
- **Bekhor Shor / Bekhor Şor** · `11EK`, `11b` · Lev 17:11 kan yasağının iki sebebi; rakia = hava.
- **Chizkuni** · `11EK`, `11b` · Lev 17:11 dilbilgisi notu; Lev 11:6; rakia.
- **Dunash ben Labrat** · `11EK` · `בלימה` = `מישור`. *Yalnızca Raşi'nin aktarımıyla; birincil metin `[DOĞRULANMADI]`.*
- **İbn Ezra (ö. 1167)** · `11EK`, `11b` · Eyüp 26:7; **İşa 40:22 ("ayete gerek yok, bu kesin kanıtlarla bilinir")**; Vaiz 1:6-7 ("Süleyman sebebi açıklamadı"); Mez 104:5 `אֵין לָהּ תְּנוּעָה`; Yar 1:6 (Saadia'yı reddi); Lev 11:3; Yar 7:11; Dan 4:8; Eyüp 38:31 (Kimah = Aldebaran).
- **Meiri** · `11b` · Mez 104:5 merkezîlik. **[künye eksik]**
- **Metsudat David / Metsudat Tsiyon** (David Altschuler ve oğlu Hillel, ~1753-1782) · `11EK`, `11b` · Kopernik sonrası olduğu için her kullanımda tarihi işaretlenmiş; tek başına kilit kurmak için kullanılmamış.
- **Radak (David Kimhi, ö. 1235)** · `11EK`, `11b` · İşa 40:22 (`חוג` = gökler); Mez 104:5 (Ptolemaik gerekçe, `עָגֹל כַּכַּדּוּר`); Yar 1:6 (rakia = hava); Yar 7:11; 1 Sam 2:8; Mez 75:4; 2 Kr 7:2; Yeşu 10; Yar 17:12; Yar 30:37.
- **Radak, *Sefer HaShorashim*** — kök `רקע`, `גרר`, `רנב` · `11b` · Rakia'yı dövülmüş metal ailesine koyması; `גֵּרָה`'nın iç anatomi tanımı; `ארנבת` = "bilinen bir hayvan" (Rabbi Yonah nakliyle). *İbranice kök maddelerinin geri kalanı (`חוג`, `בלם`, `נבך`, `עדן`, `גרע`) `[DOĞRULANMADI]` (`11EK`).*
- **Ralbag (Gersonides, ö. 1344)** · `11EK`, `11`, `11b` · Eyüp 26:7 ("doğa biliminde açıklandığı gibi"); Eyüp 26:10; 36:27; 38:16; 38:31; **Yeşu 10:12-13 (usturlap ve çeyrek daire ile güneşin durmadığı savunusu)**; Eyüp 37:18.
- **Ralbag, *Milḥamot HaŞem* VI** · `11b` · Gök cisimleri üzerinde peygamber eliyle mucize olamayacağı.
- **Rambam (Maimonides, ö. 1204), *Delâletü'l-Hâirîn / Moreh Nevukhim* II:8 · III:14 · III:46 · III:49** (Friedländer çevirisi) · `11EK`, `11`, `11b`, `11c` · Gelenek-içi itiraz: Bilgeler'in astronomisi peygamberî otoriteye dayanmaz; kan yasağının Keldanî gerekçesi; sünnet ve 8. gün ("ilk yedi gün çok zayıf ve narin").
- **Ramban (Nahmanides, ö. 1270)** · `11EK`, `11b` · Eyüp 26:7; 38:16; **Eyüp 38:31 ("birbirine bağlı yıldızlar, tek burç, ayrılmazlar")**; Lev 17:11; Lev 11:6; Lev 11:13; Yar 1:6-8; Yar 30:37; Eyüp 36:27.
- **Raşi (ö. 1105)** · `11EK`, `11b` · Eyüp 26:7; 36:27; 38:16; 38:31; İşa 40:22 (`compas`); İşa 22:18; Vaiz 1:5-7; Yar 1:6 (`קָרְשׁוּ`); Yar 7:11; Mez 75:4; Mez 93:1; Yeşu 10:12-13; Yar 17:12; **Yar 30:38 (maternal impression mekanizması)**; Özd 8:27; Eyüp 22:14. *Eyüp şerhinin bütünüyle Raşi'ye ait olup olmadığı `[DOĞRULANMADI]`; Sefaria'da boş dönen maddeler `11b` listesinde.*
- **Rabbenu Avraham ben ha-Rambam (ö. 1237), *Ma'amar al Odot Deraşot Ḥazal*** · `11b` · Bilgeler'in tıp/bilim/astronomi sözlerinde bağlayıcı olmadığı. *Bölüm/sayfa numarası `[DOĞRULANMADI]`.*
- **Saadia Gaon (ö. 942)** ve ***Tafsir Rasag*** · `11EK`, `11b` · Yar 17:12 (yalnızca hukuk); rakia hakkındaki görüşü **yalnızca İbn Ezra'nın aktarımıyla** — `[DOĞRULANMADI]`. *Eyüp ve İşaya tefsirleri (Judeo-Arapça) `[DOĞRULANMADI — Sefaria'da yok]`.*
- **Sforno** · `11b` · Lev 11:6 — Sefaria'da boş döndü. `[DOĞRULANMADI]`
- **Yonah ibn Cenah, *Kitāb al-Uṣūl / Sefer HaShorashim*** · `11EK`, `11b` · Protokolün istediği sözlük; **hiçbir görüşü kullanılmadı**. `[DOĞRULANMADI — dijital nüsha bulunamadı]`
- **Yosef Kimhi** · `11b` · Yar 30:37 (Radak aracılığıyla). **[künye eksik]**
- **Dışlananlar (kayıt için):** **Malbim** (1809-1879), ***Chelkat Mechokek***, ***Tikvat Enosh***, ***Steinsaltz*** — 19. yy ve sonrası oldukları için `11EK`'te tümüyle dışlandı.

### 3.3 · Hıristiyan gelenek (Kilise Babaları ve sonrası)

- **Ambrosius** · `11c` · Lk 17:34-36 alegorik okuma (catenabible katenası).
- **Aquinas, *Summa Theologiae* I q.68 a.1 ve a.3** (~1270) · `11`, `11c` · Yanlışlanan yorumun terk edilmesi; "Musa cahil bir halka hitap ediyordu".
- **Büyük Gregorius** · `11c` · Hardal tanesi alegorik okuma.
- **Calvin, *Genesis Şerhi* 1:16** (1554) · `11`, `11c` · Akomodasyon ilkesi.
- **Hieronymus** · `11c` · Hardal tanesi: "Birçok kişi... okur" + simgesel yorum.
- **Hilarius** · `11c` · Hardal tanesi alegorik okuma.
- **Kyrillos (İskenderiyeli)** · `11c` · Lk 17:34: "yatak, rahatın simgesidir".
- **Nyssalı Gregorios, *On Virginity / Bekâret Üzerine*, böl. 19** · `03b`, `11e` · Çık 15:20 "Hârûn'un kızkardeşi" üzerinden Meryem tipolojisi — Tiflis A-144'ün tekil olmadığının kanıtı.
- **Theophylaktos** · `11c` · Lk 17:34-36 ve hardal tanesi alegorik okuma.
- **Taranmayanlar (kayıt için):** **Theodoretos, Ambrosius, Isidoros, Nyssalı Gregorios** — İbr 11:3 ve 2Pt 3:10 üzerine yorumları `11c`'de taranmadı.

---

## 4 · MODERN AKADEMİK LİTERATÜR

- **Abel** (1924) · `11e` · Gürcü Lectionary'sinin tarihlemesi (Avner aracılığıyla). **[künye eksik]**
- **Ahmed, Shahab, *Before Orthodoxy*, Harvard, 2017** · `06/07` · Garanik: erken Müslümanlar olayı tarihsel gerçek sayıyordu → "utandırıcı ölçüt" öncülü çöküyor.
- **al-Jallad** · `06/07` · Safaitik ~40.000 metin: "fırsatçı grafiti değil bir yazı geleneği". **[künye eksik]**
- **Al-Jallad & Sidky**, DOI `10.1111/aae.12203` · `03` · 40+ Paleo-Arapça metinde eski tanrılara tapınma yok; Rīʿ el-Zallāle yazıtı. **[künye eksik — başlık, dergi, yıl, sayfa yok; yalnızca DOI]**
- **al-Sarhan** (NYT 2015) · `01` · Parşömen ≠ yazı tarihi; basında eleştirel kanat. **[künye eksik]**
- **Andrae** · `06/07` · Patolojik açıklamaların reddi: "kesinlikle reddedilmelidir". **[künye eksik]**
- **Andrew ve ark. (1987), *Blood* 70(1):165** · `11EK` · Yenidoğan pıhtılaşma faktörü referans tablosu. `[DOĞRULANMADI — yayıncı 403 döndürdü]`
- **Anthony, Sean (2019)** · `06/07` · Garanik: akademik eğilim tarihselliği reddetmeye kaymış. **[künye eksik]**
- **Anthony, Sean (2020)** · `06/07` · Alanın en güncel kaynak-eleştirel çalışması; rekonstrüksiyonu geleceğe bırakıyor. **[künye eksik]**
- **Avner, Rina, *The Kathisma Church and Monastery of Mary Theotokos on the Jerusalem–Bethlehem Road: Final Report of the 1992, 1997, 1999 and 2000 Excavation Seasons*, IAA Reports 69, Jerusalem: Israel Antiquities Authority, 2022. ISBN 9789654067546** · `11e` · Kathisma'nın stratigrafisi; hurma mozaiğinin Emevî tarihi. *2-9. bölümler okunmadı — `[DOĞRULANMADI]`.*
- **Aziz, Hasan, "Did Prophet Mohammad (PBUH) have epilepsy? A neurological analysis", *Epilepsy & Behavior* 103, Part A (Şubat 2020), makale no. 106654**, DOI `10.1016/j.yebeh.2019.106654`, PMID `31822396` · `06/07`, `08ÖN`, `08/10` · Nörolojik açıdan "çok az destekleyici kanıt". **[KÜNYE TAMAMLANDI — K-097]** *(PubMed kaydı: tek yazar Hasan Aziz, makale numarası, DOI ve PMID. **✅ METİN BİRİNCİ ELDEN OKUNDU (K-101).** Makale **açık erişim, CC BY-NC-ND** — K-097'nin "ÜCRETLİ" notu yanlıştı. Çekirdek dayandı ve üç somut delil eklendi (`oseeb`/`omeeb` filolojik hatası · Taberî/İbn İshak/İbn Sa'd'da terminolojik sessizlik · Gibbon-Carlyle-Watt-Davenport reddi). **Üç ihtiyat kaydı:** analiz hadis rivayetlerini klinik veri sayıyor ve Aziz ILAE'nin üç şartından yalnız birini tartışabildiğini kabul ediyor · on epizottan biri *"nöbetin bazı özelliklerini taklit ediyor"* · yazarın kendi sonucu bir kapanış değil **çağrı**. Ayrıntı `06/07` C.2'de.)*
- **Bacharach & Anwar**, *Der Islam* 89/2 (2012): 60-69 · `01` · 71-72 h.'de üç bölgesel şehâdet biçimi. **[künye eksik — başlık yok]**
- **Bannister (2014)** · `04b`, `06/07` · 3-tabanlı tekrar %52,18. **[künye eksik]**
- **Bauer** · `06/07` · Parry-Lord uygulamasına karşı. **[künye eksik]**
- **Baumstark** · `03EK` · Dua formülleri Hıristiyanlığa Yahudilikten daha yakın. **[künye eksik]**
- **Bazargan** · `04b` · 22 fazlı kronoloji; Sadeghi'nin analiz birimi. **[künye eksik]**
- **Berkes & Nocchi Macedo**, *ZPE* 229 (2024): 68-74 · `03`, `03c` · P.Hamb.Graec. 1011. **[künye eksik — başlık yok]**
- **Berthold** · `11e` · Psödo-Matta için "en erken ~650". **[künye eksik]**
- **Böwering (2008: 80)** · `12` · Gilliot'u Lüling/Luxenberg'den ayırıyor: "genuinely scholarly". **[künye eksik]**
- **Bregman** · `03` · Tanhuma 6-7. yy. **[künye eksik]**
- **Brock**, *JSAI* 9 (1987): 51-75 · `01` · Yuhanna bar Penkāyē. **[künye eksik — başlık yok]**
- **Brock, "Alexander Cycle", e-GEDSH** · `11e` · Tesei öncesi konsensüs (629/30).
- **Burke, Tony** · `03` · "Hiç var olmamış olabilecek bir Süryanice Çocukluk İncili" uyarısı. **[künye eksik]**
- **Burnet, John, *Early Greek Philosophy*, 3. bs., 1920, s. 80** · `11d` · *De Caelo* 295b10 Yunancasının aktarımı.
- **Burton** · `06/07` · Garanik: nesih doktrinine *sabab* üretme ihtiyacı. **[künye eksik]**
- **Capelle** (1943) · `11e` · Kathisma vaazları; Gürcü Lectionary'si. **[künye eksik]**
- **Cellard, Éléonore, "The Ṣanʿāʾ Palimpsest: Materializing the Codices", *Journal of Near Eastern Studies* 80/1 (2021): 1-30. DOI `10.1086/713473`** · `03`, `08/10`, `12` · **K-085'te birinci elden okundu** (Faik temin etti). Seksen folyonun kodikolojik analizi: parçalar **tam bir kodeks** oluşturuyordu; alt metin erken **Uthmânî-olmayan** bir metin ve **sahabe kodeksleriyle** (İbn Mesʿûd, Übey) sure dizisi bakımından bağlantılı. **Hilali'nin "öğretim halkası notları" tezini reddediyor** (Déroche'un çürütücü unsurlarını da aktararak). **[künye eksik — başlık yok]**
- **Coogan, *A Brief Introduction to the OT*, 4e, bl. 24** · `11d` · Eyüp'ün tarihlendirme aralığı.
- **Corpus Coranicum (BBAW)** — veritabanı "Texte aus der *Umwelt* des Korans" · `00b`, `01`, `03b` · Kurumsal konum: *Umwelt*, *Quellen* değil.
- **Crone, Patricia**, *openDemocracy* 2008 · `01` · "Muhammed'in var olduğundan şüphe yoktur". **[künye eksik — başlık yok]**
- **Crone & Cook, *Hagarism*** · `00b`, `01` · Revizyonist kanat. **[künye eksik — yıl, yayıncı yok]**
- **Dalley** (çeviri) · `11d` · *Enuma Eliş* IV. **[künye eksik]**
- **Dayeh (2019)** · `06/07` · *Ümmî* = "ikisi birden". **[künye eksik]**
- **de Blois**, *JQS* 5/1 (2003): 92-97 · `03`, `03b` · Luxenberg: "not a work of scholarship but of dilettantism". **[künye eksik — başlık yok]**
- **Debié, Muriel, *Alexandre le Grand en syriaque: Maître des lieux, des savoirs et des temps*, Bibliothèque de l'Orient chrétien 7, Paris: Les Belles Lettres, 2024, 656 s. ISBN 9782251454900** · `11e` · 6. yy arketip + 628 eklemesi. *Kitap okunmadı; yalnızca Jouanno'nun BMCR incelemesi üzerinden — `[DOĞRULANMADI]`.*
- **Déroche** · `00a`, `00b`, `01` · Başlangıç literatürü; Aralık 2015 radyokarbon çekincesi `[DOĞRULANMADI — hiçbir yayın künyesi yok]`. **[künye eksik]**
- **Di Branco** · `11e` · Zülkarneyn kaynağını Himyerî kral geleneklerine bağlıyor; Tesei reddediyor. **[künye eksik]**
- **Di Segni** · `11e` · Kathisma'nın ~456 tarihlemesi. **[künye eksik]**
- **Donner (2010)** · `06/07` · Hareketin birincil motivasyonu dinî; Kur'an "otuz yılı geçmeyen bir süre içinde" toplandı. **[künye eksik]**
- **Dorival**, "Maryam" bölümü · `11e` · Tiflis A-144'ün Gürcüce onomastik müphemliği; iki Yunanca tanık. `[DOĞRULANMADI — tam künye bulunamadı; Sinai yayın öncesi taslağa erişmiş]`
- **Durie (2018)** · `03` · "Hata" değil "bilinçli yeniden amaçlandırma"; `04b` · Güney Levant önerisi (van Putten reddediyor). **[künye eksik]**
- **Dye, Guillaume, *Le Coran des historiens* I (2019): 847-918** · `01` (C7) · Provenans argümanı. *Sayfa aralığı dosyalar arasında çelişiyor — bkz. Bölüm C #1.*
- ~~**Dye, Guillaume**, *Le Coran des historiens* I: 733-918~~ → **K-023'te düzeltildi.** 733-918 diye bir bölüm yok; `03` C3 artık **Dye 2012, *Partage du sacré*: 55-121** (özgün Kathisma makalesi) + **Dye, "Le corpus coranique : contexte et composition," *LCdH* I: 733-846** künyesini taşıyor.
- **Dye, Guillaume, "Le corpus coranique: contexte et composition", *LCdH* I: 733-846** · `11e` · `11e`'nin doğru saydığı künye; birincil okuma `03EK`'te s. 764-785 ve 769-778 aralıklarından yapıldı.
- **Dye, Guillaume, "Lieux saints communs, partagés ou confisqués: aux sources de quelques péricopes coraniques (Q 19:16-33)", in I. Dépret & G. Dye (éds.), *Partage du sacré*, 2012, 55-121** · `11e` · Özgün Kathisma makalesi. *`03`'teki "Dye 2015" künyesi `11e`'ye göre hatalı.*
- **Dye, Guillaume, "The Qurʾanic Mary and the Chronology of the Qurʾān", in G. Dye (ed.), *Early Islam: The Sectarian Milieu of Late Antiquity?*, Bruxelles: Éditions de l'Université de Bruxelles, 2023, 159–201** · `11e` · Sinai'nin hedef aldığı en yeni formülasyon. **K-047: tam metin birinci elden okundu (`03-05-11-EK2-dye-2023.md`); Ö-2 kararı buradan verildi.**
- **Dye, Guillaume, "The Qurʾān and its Hypertextuality"** · `03c` · Künye doğrulandı. **[künye eksik — yayın yeri ve yıl yok]**
- **Dye, Guillaume, "Demons, Jinns and Figures of Evil"** · `03EK` · `[DOĞRULANMADI]` **[künye eksik]**
- **Eder**, *DSH* 30/2 (2015) · `04b` · Güvenilir yazar atfı için asgari 2.500-5.000 kelime. **[künye eksik — başlık yok]**
- **Ehrman blog** · `01` · Shoemaker'ın çözünürlük itirazının ikinci kanalı. **[künye eksik]**
- **Evans & Berggren** · `11d` · Geminos *Isagoge* aracı. **[künye eksik]**
- **Farah** · `06/07` · Patolojik açıklamaların reddi. **[künye eksik]**
- **Farès** · `03EK` · Kilwa (Hicaz'ın kuzeyindeki Hıristiyan izleri). **[künye eksik]**
- **Firestone, Reuven, "Azar", *Encyclopaedia of the Qurʾān* I: 192-193** · `03`, `03c`, `12` · Âzar adının İbranice *Eliʿezer*'den türediği "en yaygın kabul gören görüş"; Firestone'un kendi alternatifi (ʿEzer = Terah). Proje boyunca **ters-atıf** olarak tespit edilen kalem (K-014, K-018).
- **Flowers, Adam, "Reconsidering Qurʾanic Genre", *Journal of Qurʾanic Studies* 20.2 (2018): 19-46**, DOI `10.3366/jqs.2018.0336`, Edinburgh UP / Centre of Islamic Studies, SOAS · `04b` · Âl-i İmrân'da 34 sözce ve dokuz edebî tür. **✅ KÜNYE TAM + METİN BİRİNCİ ELDEN OKUNDU (K-098).** *(Sayı numarası tartışması kapandı: makalenin kendi künye satırı **20.2** diyor; K-097'nin gördüğü JSTOR 20/3 izi yanlıştı. Arşivin özgün kaydı doğruymuş.)* **İçerik notu:** çekirdek dayandı; sayının Flowers'ın kendi ifadesinden daha sert aktarıldığı, dokuz türün üç katmanlı olduğu, makalenin bir yöntem önerisi olduğu ve **yazarın dn. 45'te bu kullanıma şerh düştüğü** `04b` C'de kayıtlı.
- **Foley (2005)**; ***SCHS* 3-4 ve 6** · `06/07` · Avdo Međedović'in 12.311 ve 13.326 dizelik icraları. **[künye eksik — ADAY BULUNDU, TEYİT EDİLMEDİ (K-097)]** *(Aday: John Miles Foley, "Analogues: Modern Oral Epics", in Foley (ed.), *A Companion to Ancient Epic*, Blackwell 2005, böl. 14, DOI `10.1002/9780470996614.ch14`. **Aday olarak kaydediliyor, doğrulanmış değil** — bölümün dize sayılarını verdiği görülmedi. Asıl birincil kaynak zaten Foley değil, Milman Parry Koleksiyonu'nun **Serbo-Croatian Heroic Songs** ciltleridir ve bunların künyesi **K-097'de bağımsız değerlendirmelerden doğrulandı**:
  - **c. III:** Avdo Međedović, *The Wedding of Smailagić Meho*, coll. Milman Parry, ed. Albert B. Lord & David E. Bynum, Cambridge MA: Harvard UP 1974, xii+326 s., ISBN `9780674801639` *(künye: *Classical Review* değerlendirmesi)*. c. IV aynı eserin İngilizce çevirisi.
  - **c. VI:** *Ženidba Vlahinjić Alije · Osmanbeg Delibegović i Pavičević Luka*, coll. Milman Parry, ed. David E. Bynum, Publications of the Milman Parry Collection, Texts and Translations Series no. 4, Cambridge MA: Harvard UP 1980, 334 s., ISBN `9780674801660` *(künye: *Slavic Review* değerlendirmesi)*.
  **Dize sayıları bu ciltlerden okunmadı; arşivdeki 12.311 ve 13.326 rakamları hâlâ ikinci eldendir.**)*
- **Međedović, Avdo, *"Osman Delibegović i Pavičević Luka"*, *Pjesma na pločama* (söylenen hâl), Nikola Vujnović transkripsiyonu, tamamlanma: Dubrovnik, 30 Temmuz 1937** — **Harvard Milman Parry Collection of Oral Literature**, iki cilt:
  - **c. I:** `URN-3-HLNC.MPCOL-753627` · Parry metin **12.389** · Ploča 5712→ · **17-20 Temmuz 1935** · 387 s. · satır 1-~7.136
  - **c. II:** `URN-3-HLNC.MPCOL-104583` · Parry metin **12.441** (*Pjevanje II, nastavak*) · Ploča 6471-6561 · **1-3 Ağustos 1935** · 334 s. · satır ~7.137-**13.345**

  · `06/07` · **✅ İKİ CİLT DE BİRİNCİ ELDEN OKUNDU (K-102 + K-103).** Faik temin etti. **Satır sayısı kaynağın kendisinden ölçüldü: 13.345** — arşivin ikinci elden rakamı **13.326**, fark 19 satır (**%0,14**). Süreklilik dört noktadan doğrulandı (s. 200 → 3.680 · s. 387 → ~7.136 · küm. s. 554 → ~10.180 · küm. s. 721 → 13.345; ort. 18,51 satır/sayfa). **Kip kesin: SÖYLENEN, yazdırılan değil** — yani arşivin *"üretip icra edebiliyor"* cümlesi birincil kaynaktan doğrulandı. *(K-102 yalnız c. I elde iken bir kip ayrımı öne sürmüştü; **K-103'te geri alındı**.)*
- **Međedović, Avdo, *SMAILAGIĆ MEHO*, "Text No. 35", daktilo metni, 341 s., 25 Mayıs 1950; kayıt: Albert B. Lord, tel kayıt cihazı** — **Harvard MPCOL `URN-3-HLNC.MPCOL-134398`** · `06/07` · **✅ BİRİNCİ ELDEN OKUNDU (K-104).** Faik temin etti. **Ölçülen uzunluk: 8.488 dize** (son dört satır tek tek numaralı; şiir s. 340'ta biter, ss. 340-341 Lord-Avdo röportajı). **⚠ ARŞİVİN ANDIĞI 12.311 DEĞİL** — o 1935 malzemesi; bu 1950'de ayrı bir icra ve 12.311'i ne doğrular ne çürütür (**İ-72 açık**). **Asıl değeri röportajda:** Avdo on beş yıldır şarkıyı hiç söylememiş (*"Allah korusun"*), sebep dinleyicisizlik, ağa-bey listesini atladığını kendi söylüyor, buna rağmen *"hiçbir şey eklemedim"* diyor. Sol kenarda başka bir sürümle **elle kolasyon numaraları**. Ayrıntı `06/07` B.2'de.
- **Fraenkel, S., *Miscellen*, 72** (= *ZDMG* 56, 1902: 72) · `03` · Âzar/Eliʿezer türetme zincirinin başı.
- **Freemon (1976)** · `06/07` · Patolojik açıklama, temkinli evet. **[künye eksik]**
- **Friedländer** (çeviri) · `11b` · Rambam *Moreh Nevukhim*. **[künye eksik]**
- **Friedman**, *Der Islam* 87 (2012): 130-156 · `04b` · Neuwirth'in yapısal bölümlemesi "zorunlu olarak öznel". **[künye eksik — başlık yok]**
- **Fudge**, *BSOAS* 88/3 (2025): 477-492 · `01` · Shoemaker eleştirisi; s. 479, 481, 488, 489, 490. **[künye eksik — başlık yok]**
- **Gainsford, Peter (Kiwi Hellenist)** · `11d` · MÖ 400 eşiği; Homeros'ta tunç göğün mecazîliği; Asur→Ege edebî havzası. **[künye eksik — blog yazıları, `11d` kaynak listesinde URL'lerle]**
- **Gallez, Édouard-Marie** — doktora: teoloji ve dinler tarihi, Strasbourg 2004, danışman Roland Minnerath · `03`, `03b` · Akademik olmayan; karşı tarafın temsilcisi sayılamaz. **[künye eksik — eser adı verilmemiş]**
- **Garitte** (1958: 301-302; 23-27) · `11e` · Gürcü Takvimi edisyonu. **[künye eksik]**
- **Geiger** · `03` · 19-20. yy oryantalistleri arasında "hata/karışıklık" konumu. **[künye eksik]**
- **Gerlach (2019)** · `01c` · Güncel grafiti külliyat sayıları için aranacak bölüm. **[künye eksik]**
- **Ghabban & Hoyland**, *AAE* 19/2 (2008): 210-237 · `01` · Zuhayr kitabesi. **[künye eksik — başlık yok]**
- **Ghaffar** · `03` · "Kur'an öngerektirir ⇒ Targum erken" — döngüsel. **[künye eksik]**
- **Gijsel & Beyers, CCSA 9-10, Turnhout: Brepols, 1997** · `11e` · Psödo-Matta'nın telifi: 7. yy'ın ilk yarısı.
- **Gilliot, Claude** — kanallar: ***REMMM* 129: 31-56**; **Reynolds (ed.), *The Qur'ān in its Historical Context*, Routledge 2007: 88-108**; ***EQ* (Brill), "Informants" maddesi**; **Rippin & Tottoli (ed.), Brill Festschrift 2015** · `03`, `03b`, `12` · İnformant/targum tezi; kilit filolojik dayanağı (`mubīn` causative) Sinai/Stewart tarafından kesilmiş.
- **Gobillot, Geneviève**, *Pardès* 2011/2, no. 50: 131-154, DOI `10.3917/parde.050.0131` · `03`, `03b`, `12` · Kur'an = Kitabımukaddes ve apokriflerin "guide de lecture"ı. *Akademik resepsiyonu **sıfır** (K-018).* **[künye eksik — makale başlığı verilmemiş]**
- **Goldfeld**, *Der Islam* 57, 1980 · `06/07` · *Ümmî* dogmasının kademeli gelişimi. **[künye eksik — başlık ve sayfa yok]**
- **Görke**, *Arabica* 65, 2018: 31-63 · `06/07` · Zeyneb anlatısının 3./9. yy'da ortaya çıkışı; "motivasyon karanlıkta kalıyor". **[künye eksik — başlık yok]**
- **Griffith, Sidney, *The Bible in Arabic*** · `00b` · Başlangıç literatürü. **[künye eksik — yıl, yayıncı yok]**
- **Griffith, Sidney, *The Bible in Arabic* (2013), ~21-23 ve dn. 45, 47, 50** · `12` · Gilliot'a hakemli cevap.
- **Griffith, Sidney**, *JIQSA* 6/1 (2021): 137-166, "The Narratives of 'the Companions of the Cave,' Moses and His Servant, and Dhū 'l-Qarnayn in Sūrat al-Kahf" · `03`, `03c`, `11e` · **Kapsam: yalnızca sure 18.** Doğrudan metinsel bağımlılığı reddediyor.
- **Grohmann (1932/1952)** · `01` · PERF 558. **[künye eksik]**
- **Grossfeld** · `03` · Targum Şeni'yi İslam öncesine tarihliyor. **[künye eksik]**
- **Günther**, *EQ* v, 399-402 · `06/07` · *Ümmî* dogmasının 8. yy'dan itibaren gelişimi; "kesin olarak karara bağlanamaz".
- **Harrak, A., *The Chronicle of Zuqnin*, Parts I-II ve Parts III-IV** · `11e` · Zuqnin Vekayinamesi çevirisi; dn. 247 `yammā saryā`. **[künye eksik — yayın yeri/yılı verilmemiş]**
- **Hawk (NASSCAL)**, *The Gospel of Pseudo-Matthew and the Nativity of Mary* · `11e` · Psödo-Matta tarihlemesi.
- **Heath** · `11d` · Kleomedes'in tarihi: MÖ 1. yy ortası. **[künye eksik]**
- **Heidemann**, *The Qurʾān in Context*, Brill 2010: 166-186 · `01` · Sikkelerde Muhammed ve Kur'an ayetlerinin ilk görünümü. **[künye eksik — bölüm başlığı yok]**
- **Hilali (2017), *The Sanaa Palimpsest*** · `03`, `03c`, `08/10`, `12` · Ṣanʿāʾ 1'in bir okul alıştırması olduğu tezi (azınlık görüş). `[DOĞRULANMADI — erişilemedi; folyo 22-23 kapsamı bilinmiyor]`
- **Horn, Cornelia & Phenix, Robert**, *Hugoye* 6 (2003) · `03b` · Luxenberg'i savunan "çok az" isimden. **[künye eksik — başlık ve sayfa yok]**
- **Horovitz, J., *Jewish proper names*, 157** · `03` · Âzar/Eliʿezer türetme zinciri.
- **Howden (1873)** · `06/07` · Patolojik açıklamanın psikiyatriye girişi. **[künye eksik]**
- **Hoyland, Robert, *Seeing Islam as Others Saw It*** · `00b` · Başlangıç literatürü. **[künye eksik — yıl, yayıncı yok]**
- **Hoyland, Robert**, *JSAI* 21 (1997): 92 · `01` · Erken kitabelerde Kur'an alıntısının harmanlanmış biçimi. **[künye eksik — başlık yok]**
- **Hoyland, Robert (1997: 96)** · `01b` · "Belirsiz monoteizm" değil, tam teslimiyet (Imbert aracılığıyla).
- **Hoyland, Robert (2011)** · `03` · Mekke/Yesrib/Hayber'de tek bir açıkça Yahudi yazıt yok. **[künye eksik]**
- **Hoyland, Robert** · `06/07` · Yazı evrimi sık yazma pratiğini varsayar; 7. yy Arabistan'ı "bir avuç grafiti". **[künye eksik]**
- **Iafrate** · `03` · Targum Şeni'yi 10. yy'a tarihliyor. **[künye eksik]**
- **Imbert, Frédéric, "L'Islam des pierres : l'expression de la foi dans les graffiti arabes des premiers siècles", *REMMM* 129 (2011): 57-78. DOI 10.4000/remmm.7067** · `01b`, `01c`, `08ÖN` · Grafiti frekansları; peygamberî figürün ~65 h. civarında ortaya çıkışı; *argumentum ex silentio* uyarısı.
- **Imbert, Frédéric, "Graffiti islamiques du début de l'Islam : nouvelles découvertes en Arabie Saoudite", *CRAI* 157/2 (2013): 665-674. DOI 10.3406/crai.2013.95229** · `01b`, `01c`, `08ÖN` · Qārat Nīṣa ve al-Murakkab; 'Ömer b. el-Hattâb imzası.
- **Imbert, Frédéric, "Le Coran dans les graffiti des deux premiers siècles de l'Hégire", *Arabica* XLVII (Brill, Leiden, 2000): 381-390** · `01`, `01b`, `01c`, `08ÖN` · Kuzey Ürdün korpusunda %8 doğrudan ayet; anlam düzeyinde varyant yok; "iki hızlı Kur'an sistemi" ve **ters-etki hipotezi**. *Sayfa aralığı **kapandı (K-023)**: 381-390 doğrudur (`01c` D-2 birinci elden PDF okuması); `01b`'nin 384-390 notu düzeltildi.*
- **Jastrow (1903) · BDB (1906) · Klein (1987) · HALOT · Gesenius** · `11EK`, `11b` · `[MODERN SÖZLÜK — kanıt değeri yok]`; Jastrow'un alıntıladığı Talmud/Midraş pasajları yalnızca birincil kaynaktan doğrulandığında kullanıldı.
- **Jeffery, Arthur, *The Foreign Vocabulary of the Qurʾān* (1938): 53-55** · `03` · Âzar zinciri; Marracci'nin Eusebios yanlış okumasının çürütülmesi.
- **Jeffery** (madde sayısı 318) · `04b` · Yalnızca Kerr'in beyanı. `[DOĞRULANMADI]`
- **Johns, Jeremy**, *JESHO* 46/4 (2003): 415-416, 418, 419, 427, 429 · `01` · Kubbetü's-Sahra kitabeleri; 22-65 h. sessizliği; "devlet henüz yoktu" argümanı. **[künye eksik — başlık yok]**
- **Jones**, *Islamic Culture* 72/4 (1998) · `01` · PERF 558'de i'câm. **[künye eksik — başlık ve sayfa yok]**
- **Jouanno, Corinne**, Debié incelemesi, **BMCR 2024.09.05** · `11e` · Debié'nin tarihlemesinin tek erişim kanalı.
- **Kalimi** · `03` · Targum Şeni'yi İslam öncesine tarihliyor. **[künye eksik]**
- **Kavvadas** · `11e` · Antakyalı Severus homilisinin aktarımı. **[künye eksik]**
- **Kent (2025)** · `06/07` · Patoloji tartışmasının kökeni Hıristiyan polemiğinde. **[künye eksik]**
- **Kermani, Navid, *Gott ist schön*** · `04b` · İ'câz teorisinin estetik etkiden beslenmesi. `[DOĞRULANMADI — doğrudan erişilemedi, Stewart'ın tanıtımı üzerinden]` **[künye eksik — yıl, yayıncı yok]**
- **Kerr** · `04b` · *Allāh*'ın morfo-fonetiği Suriye-Filistin'e işaret ediyor; Kur'an'ın kelime sayısı "3.000-7.000". **[künye eksik]**
- **Kiel**, TheTorah.com · `03`, `03c`, `12` · *Ur Kasdim* kelime oyunu; **yön hükmü vermiyor** — proje boyunca tespit edilen birinci ters-atıf (K-014, K-015). Derece **C** (hakemli yayın değil). **[künye eksik — makale başlığı ve tarihi verilmemiş]**
- **Kilâbî (1995)** · `01b` · Badâ külliyatı (210 grafiti). **[künye eksik]**
- **King**, *JLARC* 2009 · `03` · Luxenberg'in bazı okumalarını onaylıyor, meta-teoriyi reddediyor. **[künye eksik — başlık ve sayfa yok]**
- **Klar**, *JQS* 19/1 (2017): 102-121 · `04b`, `06/07` · Bannister eleştirisi; kontrol korpusu yok. **[künye eksik — başlık yok]**
- **Zahniser, A. H. Mathias, "The Miraculous Birth Stories in the Interpretation of Sūrat Maryam (Q 19): An Exercise in a Discourse Grammar of the Qurʾan", in Marianna Klar (ed.), *Structural Dividers in the Qurʾan*, Routledge Studies in the Qurʾān, Abingdon/New York: Routledge, 2021 [2020]: 92-140** — burada ss. 134 ve 137 · `03`, `03c` · "Doğrudan türev bir ilişki kurulmuş değil, varsayılmıştır." **[K-037'de yanlış atıf düzeltildi: Klar cildin EDİTÖRÜ, bölümün yazarı Zahniser. K-089: bu düzeltme `12b`ye ilk kez işlendi.]** `[DOĞRULANMADI — bölüm metni okunmadı; önizleme s. 43'te bitiyor]`
- **Klar** · `11e` · Zülkarneyn bağımlılığını reddediyor; Tesei ikna edici bulmuyor. **[künye eksik]**
- **Kropp, Manfred (2015)** · `03b` · Geʿez üzerinden somut aktarım mekanizmaları; Sinai: "I find none of this remotely compelling." `[DOĞRULANMADI — yalnız Sinai'nin aktarımı üzerinden]`
- **Lane** (sözlük) · `09` · `ṣulb`; `mūsiʿūn`de sürekli/geçişsiz anlamın kayıtlı olmaması. **[künye eksik]**
- **Lawson, Todd**, Gallez incelemesi, *JAOS* 133/3 (2013): 557-559 · `03b` · Künye doğrulandı, **metni okunamadı** `[DOĞRULANMADI]`.
- **Lecker** · `06/07` · Medine Sahifesi'nin otantikliği. **[künye eksik]**
- **Lindstedt (2018): 164** · `03` · Yesrib Yahudi cemaati epigrafide ve edebiyatta iyi tanıklanıyor. **[künye eksik]**
- **Lindstedt (2024): 275** · `03` · 400-600 CE Arabistan yazıtlarının tamamı tektanrıcı. **[künye eksik]**
- **Little, Joshua J., "On the Historicity of ʿUthmān's Canonization of the Qur'an, Part 1: The State of the Field," *JIQSA* 10/1 (2025): 102-172**, DOI `10.1515/jiqsa-2025-0016`, CC BY · `01` · Uthmânî vs Haccâcî hipotez. **K-050: tam metin birinci elden okundu (`01d`); künye ve içerik kapandı.** Part 2-3 izlemede (İ-61)
- **Lord** · `04b`, `06/07` · "Sözlü gelenekte 'asıl' fikri mantıksızdır"; hapax dağarcığı. **[künye eksik]**
- **Luxenberg, Christoph (takma ad), *Die Syro-aramäische Lesart des Koran. Ein Beitrag zur Entschlüsselung der Koransprache*, Berlin: Das arabische Buch, 2000 [gözden geçirilmiş İng. çev.: *The Syro-Aramaic Reading of the Koran*, Berlin: Verlag Hans Schiller, 2007]** · `00a`, `00b`, `03`, `03b` · Kur'an = yanlış anlaşılmış Süryani lectionary; **fiilen reddedilmiş**. *(Künye: Dye XVIII kaynakçası, birinci elden — K-060.)*
- **Lüling, Günter (1928-2014), *A Challenge*, 64-65** · `03`, `03b` · Hıristiyan-Arap strofik ilahiler tezi; `circulus hermeneuticus` itirafı. **[künye eksik — tam başlık, yıl, yayıncı yok]**
- **Macdonald–Stein hattı** · `06/07` · "Okuryazar-olmayan bir toplumun içindeki okuryazar kişiler". **[künye eksik]**
- **Marracci, *Prodromus* iv, 90** · `03` · Eusebios'u yanlış okuma (Jeffery aracılığıyla).
- **Marx, Michael** · `03b` · "The Quran did not arise in a vacuum" ama "it is not a copy-and-paste job". **[künye eksik]**
- **Marx & Jocham**, *FZIT* 2 (2015): 9-43 · `01` · Dört fragmanın tarihlenmesi; tarihli kontrol malzemeleriyle kalibrasyon. **[künye eksik — başlık yok]**
- **McKay–Bar-Natan–Bar-Hillel–Kalai**, *Statistical Science* 14/2, 1999 · `04` · *Savaş ve Barış*'ın İbranicesinde eşdeğer "kodlar". `[DOĞRULANACAK — "şu an hafızadan yazılmıştır" (dosyanın kendi kaydı)]` **[künye eksik — başlık ve sayfa yok]**
- **Megahed (2011)**, *Anthropologie* 49/2 · `11d` · Ankhmahor ve Djedkare kabartmaları; sünnet yaşı. **[künye eksik — başlık yok]**
- **Metzger, Bruce, *A Textual Commentary*** · `11c`, `11d` · Lk 23:45 varyantı. `[DOĞRULANMADI — kitaba erişilmedi, sayfa numarası verilmiyor]`
- **Meyer, "Beyond Syncretism", s. 57** · `03EK` · Mühtedilerin temellük süreci. `[DOĞRULANMADI]` **[künye eksik]**
- **Mingana** (yüzde dağılımı) · `04b` · `[DOĞRULANMADI — kullanılmamalı]`
- **Moore, Keith** · `09` · 39:6 "üç karanlık" eşlemesi. Yayın yeri: ***JIMA* 18 (1986): 15-16**; ***The Developing Human*, "Islamic Additions", ayrı Cidde baskısı (Zindani ile ortak, 1983)**. Elsevier ana baskılarında yer almıyor.
- **Morris (2018)** · `03` · Ptolemaios'un Macoraba özdeşliğinin çökmesi. **[künye eksik]**
- **Motzki, Harald**, *Der Islam* 78 (2001): 1-34 · `00b`, `01` · İsnâd-cum-matn; al-Zuhrī'de (ö. 124/742) kesişim. **[künye eksik — başlık yok]**
- **Moulton-Milligan, s. 195** · `11c` · Wallace'ın atfı. `[DOĞRULANMADI]` `[MODERN SÖZLÜK]`
- **Muir (1858-61)** · `03` · 19-20. yy oryantalistleri. **[künye eksik]**
- **Munt, "No Two Religions"** · `03EK` · Dye'ın "en güncel çalışma" dediği kaynak. `[DOĞRULANMADI — okunmadı]` **[künye eksik]**
- **Muramoto (2014)** · `06/07` · Retrospektif teşhis ölçütü: kaynak yakınlığı şartı. **[künye eksik]**
- **Musallam, B., *Sex and Society in Islam*, Cambridge UP 1983, s. 54 ve s. 56** · `09` · Galen'in dört dönemi ve Kur'ânî terimlerle adlandırılması; ortaçağ "üç karanlık" konsensüsü. **Bloğun tek en önemli kaynağı.**
- **Nehmé** · `03EK` · Dûmat el-Cendel yazıtları. **[künye eksik]**
- **Netzer**, *Encyclopaedia Iranica* VIII/1: 61-62 · `03` · Âzar türetmesinde bağımsız üçüncü tanık.
- **Neugebauer** · `11d` · Kleomedes'in tarihi: MS ~370. **[künye eksik]**
- **Neuwirth, Angelika (1981)** · `04b` · Erken Mekkî surelerde 80 farklı kafiye biçimi. **[künye eksik]**
- **Neuwirth, Angelika, *Koranforschung — eine politische Philologie?* (2014)** · `03b` · Künye doğrulandı, **içerik okunmadı** `[DOĞRULANMADI]`.
- **Neuwirth & Hartwig, "Beyond Reception History", *Religions* 12(8):606, 2021** · `03b` · Paralellikleri kova 2 olarak okuma; "broader epistemic space".
- **Nevo (1993)** · `01b`, `01c` · Negev külliyatı; üç fazlı sınıflama. **[künye eksik]**
- **Noegel, "Sex, Sticks, and the Trickster in Gen. 30:31-43: A New Look at an Old Crux", JANES 1997** · `11d` · Maternal impression'ın ANE belgesinin bulunamaması.
- **Nöldeke** · `04b`, `11e` · Kronoloji; Neṣḥānā'yı 515-521'e tarihlemesi. **[künye eksik]**
- **Nöldeke–Schwally, *Geschichte des Qorāns*** · `00b` · Başlangıç literatürü. **[künye eksik — yıl, yayıncı yok]**
- **Nongbri** · `01` · Kur'an'a özgü olmayan yöntem düzeyinde eleştiri. **[künye eksik]**
- **NYU ISAW, *Ancient Jewish Sciences*, bl. 7** (açık erişim, hakemli) · `11d` · 4Q208-211; Babil 2:1 oranı; Aramice dolaylı iletim.
- **Osman (2005)** · `03` · Mühtedilerin hepsi birinci kuşak ve örgütsüz. **[künye eksik]**
- **Palmer (1993)** · `01` · Thomas the Presbyter. **[künye eksik]**
- **Peters, F. E.**, *IJMES* 23/3, 1991: 291-315 · `06/07`, `08ÖN` · Kaynaklar olaylardan "bir buçuk yüzyıl sonra". **[künye eksik — başlık yok]**
- **Powers (2011)** · `06/07` · Zeyd meselesi ve metinde değişiklik ihtimali (Q 4:12b, 4:176, *kalāla*). **[künye eksik]**
- **Powers, *Zayd*, s. 117-123** · `03EK` · `[DOĞRULANMADI]` **[künye eksik]**
- **Pregill (2021): 188** · `03`, `03b` · "Confusion" kategorisinin terki. **[künye eksik]**
- **de Prémare, Alfred-Louis (1930-2006), *Les fondations de l'islam*, Seuil 2002, s. 268, 296, 325** · `03b` · Abdülmelik/Haccâc dönemi redaksiyon tezi; *florilèges* hipotezi.
- **de Prémare, *Aux origines du Coran* (2004)** · `03b` · `[DOĞRULANMADI — okunmadı]`
- **de Prémare, "Processus de constitution"** · `03b` · `[DOĞRULANMADI — Sinai'nin atıfları üzerinden]` **[künye eksik]**
- **de Prémare** · `01b` · Grafitilerdeki kitabî çapa itirazı (Imbert REMMM §19 aracılığıyla).
- **Pritchard, *ANET*, s. 227-230** · `11d` · Aten'e Büyük İlahi.
- **Rackham · Stocks · Webster · Murray/Loeb · Taliaferro · Yonge · Temkin · Dalley** (çevirmenler) · `11c`, `11d`, `11EK` · Kullanılan çeviriler. **[künye eksik]**
- **Reeves** · `03` · Hârût-Mârût'ta aktarımın çok yönlü olması. **[künye eksik]**
- **Reinink, G. J., *Das syrische Alexanderlied: die drei Rezensionen*, CSCO 454-455, Louvain: Peeters, 1983** · `11e` · Neṣḥānā'yı 629/630'a, Herakleios propagandasına tarihlemesi; Tesei'nin hedefi.
- **Renoux (1969): 354-357** · `11e` · Ermeni Lectionary edisyonu. **[künye eksik]**
- **Reynolds, Gabriel Said, *The Qurʾān and Its Biblical Subtext*, Londra: Routledge, 2010** · `00b` · Başlangıç literatürü; arşivin fiilen kullandığı Reynolds eseri bu. *(Künye: Zellentin 2025 kaynakçası, birinci elden; kullanım Dye XVIII'de de görüldü — K-060.)*
- **Reynolds (2010) = *The Qurʾān and Its Biblical Subtext*, Londra: Routledge, 2010: 1-2** · `03` · Kur'an anlatıları yeniden anlatmıyor, gönderme yapıyor. *(Künye: Zellentin 2025 kaynakçası, birinci elden — K-060.)*
- **Reynolds (2018): 3** · `03` · "The Qurʾān has not simply borrowed material from Jews or Christians." **[künye eksik — eser adı yok]**
- **Reynolds (ed.), *The Qur'ān in its Historical Context*, Routledge 2007** · `03`, `03b` · Gilliot'un bölümü: 88-108.
- **Riess** · `11e` · Kathisma özdeşleştirmesi. **[künye eksik]**
- **Rippin, Andrew**, *BSOAS* 51/1, 1988 · `06/07` · *Esbâb-ı nüzûl*'ün haggadik-tefsirî işlevi. **[künye eksik — başlık yok]**
- **Rippin** · `04b` · Mekanizma itirazı: "bütün bu sözvarlığı nasıl sızdı?" **[künye eksik]**
- **Rippin & Tottoli (ed.)**, Gilliot Festschrift, Brill 2015 · `03b` · **[künye eksik — başlık yok]**
- **Rodinson, Maxime** · `06/07` · H5'in en açık formülasyonu; "Samimiyeti şüphe götürmez". *Fransızca orijinal yılı çelişkili (1960 vs 1961); sayfa numaraları ikincil kaynaklardan.* **[künye eksik]**
- **Rosen, Edward** · `11`, `11b` · Meşhur "Calvin / Mezmur 93" alıntısının uydurma olduğunu göstermesi; kaynağı **F. W. Farrar**'ın hatalı hafızası, **A. D. White** üzerinden yayılmış. **[künye eksik]**
- **Sadeghi, Behnam**, *Arabica* 58 (2011): 210-299 · `04b` · Stilometri: "the Qurān has one author"; dört bağımsız gösterge, 7 faz. **[künye eksik — başlık yok]**
- **Sadeghi & Bergmann**, *Arabica* 57/4 (2010): 343-436 · `00b`, `01` · Ṣanʿāʾ 1 radyokarbonu ve stemması. **[künye eksik — başlık yok]**
- **Sadeghi & Goudarzi**, *Der Islam* 87 (2012): 1-129; Tablo 3 (ss. 37-39); edisyon ss. 62-68 · `00a`, `00b`, `01`, `03`, `08ÖN`, `12` · Ṣanʿāʾ 1 edisyonu; "indirgenemez fazlalıklar"; Sure 19 kapsamı. **[künye eksik — başlık yok]**
- **Saleh** · `03` · Luxenberg'i reddedenler arasında. **[künye eksik]**
- **Sayoud (2014-2025)** · `04b` · 14 Kur'an segmenti tek küme; segment uzunluğu ~2.076 kelime. **[künye eksik]**
- **Schippers (1980)** · `06/07` · Zwettler eleştirisi: "formülsellik belirsiz bir kavramdır", yüzdeler döngüsel. **[künye eksik]**
- **Schneider** · `11e` · Psödo-Matta: 8.-9. yy, Karolenj dönemi. **[künye eksik]**
- **Schoeler, Gregor** · `00b`, `06/07` · *Hypomnema* ≠ *syngramma* ayrımı. **[künye eksik]**
- **Serjeant** · `06/07` · Medine Sahifesi'nin otantikliği. **[künye eksik]**
- **Shaddel**, *JSAI* 43, 2016 · `06/07` · *Ümmî* = "gentile". **[künye eksik — başlık ve sayfa yok]**
- **Shahîd** · `03EK` · Hicaz'da manastırcılık iddiası; Dye ayrıntılı çürütüyor. **[künye eksik]**
- **Shoemaker, Stephen** · `00b`, `01`, `03` · Revizyonist kanat; Dye-Tesei-Shoemaker hipotezi. **[künye eksik]**
- **Shoemaker, "Christmas in the Qurʾān: The Qurʾānic Account of Jesus' Nativity and Palestinian Local Tradition", *JSAI* 28 (2003): 11–39** · `11e` · Kathisma hipotezinin özgün formülasyonu.
- **Shoemaker, *Creating the Qur'an: A Historical-Critical Study*, Oakland: University of California Press, 2022** — böl. 4, 6-7; s. 14, 27, 254-255; 269 n.15, 286 n.9 · `01`, `11e`, `12` · Çözünürlük itirazı; arketip ≠ Uthmân; Kathisma aktarımının imkânsızlığı kabulü; Gilliot eleştirisi. *Böl. 4'ün tam metni `[DOĞRULANMADI]` (`01`).*
- **Sidky, Hythem, "On the Regionality of Qurʾānic Codices", *Journal of the International Qurʾānic Studies Association* 5 (2020): 133-210** · `01`, `08ÖN` · **K-087'de birinci elden okundu** (Faik temin etti). Dört ata kodeks *"şüpheye yer bırakmayacak biçimde"* kanıtlanıyor; Suriye nüshası **Ḥimṣ**'e; **neo-Basra** altgrubu; bölgesel varyant bilgisinin kanonlaşma anına ait olmayıp zamanla biriktiği. **İki kendi-sınırı kaydedildi:** şehir-metin ilişkisi *"doğrudan stemmatikten elde edilemez"*, ve çalışma *"altmışı biraz aşkın"* imlâ varyantına dayanıyor (s. 184). **Künye tamamlandı.**
- **Sidky (2019, yayımlanmamış)** · `04b` · Erken Mekkî surelerin üslupsal ayrıklığı; kararsız. **[künye eksik]**
- **Silverstein** · `03` · Hâmân etimolojisini "modern apolojetik" diye reddediyor. **[künye eksik]**
- **Silverstein (2008)** · `11e` · Hâmân'ın Ahameniş Babil'inden Firavun Mısır'ına taşınması. **[künye eksik]**
- **Sinai, Nicolai**, "When did the consonantal skeleton of the Quran reach closure?" Part I: *BSOAS* 77/2 (2014): 273-292, DOI 10.1017/S0041977X1400010X; Part II: *BSOAS* 77/3 (2014): 509-521 **(K-023: "I: 5-6" künye çelişkisi değildi — CJO önyayın PDF'inin kendi sayfalaması, "Page 1 of 20")** · `01`, `03b` · Standart *rasm*'ın 650 veya öncesine tarihlenmesi; kitabe delilinin belirsizliği; Prémare'ın teknik yıkımı. *Part II `[DOĞRULANMADI — okunmadı]` (`03b`).*
- **Sinai, "The Christian Elephant in the Meccan Room: Dye, Tesei, and Shoemaker on the Date of the Qurʾān", *JIQSA* 9/1 (2024): 57–118. DOI 10.1515/jiqsa-2023-0013** (açık erişim, CC BY 4.0; Oxford ORA uuid:473d5a54-c835-408e-b5ab-f03f1ee01ede) · `01`, `03`, `03b`, `03c`, `11e` · Karşı-hücum (fetih kaygısı yok, "Bekke", Habeşçe katman); **Excursus 1 (s. 94-109): Kathisma reddi**; Excursus 2.
- **Sinai, *Key Terms of the Qur'an*, Princeton UP, 2023** — maddeler: `zabūr`, `qaraʾa`, `bayyana`/`ʿarabī`, `ummī`; s. 61, s. 279 · `03`, `03b`, `06/07`, `09` · "Confusion" kategorisinin reddi; Luxenberg'in çekirdek denkleminin çürütülmesi; `mubīn` = "clear"; 86:5-9'un diriliş delili türü.
- **Sinai (2017)** · `03`, `12` · Kaynak metinlerin dilleri; Gilliot'u tartışmaması. **[künye eksik]**
- **Society for Old Testament Study, *Ecclesiastes* wiki** · `11d` · Vaiz'in tarihlemesi.
- **Stefanidis**, *ReOrient* 9/1 (2024): 70-95 · `04b` · "Stylometry cannot produce a chronological order." **[künye eksik — başlık yok]**
- **Stein, Peter, "Literacy in Pre-Islamic Arabia: An Analysis of the Epigraphic Evidence", in A. Neuwirth, N. Sinai & M. Marx (eds.), *The Qurʾān in Context: Historical and Literary Investigations into the Qurʾānic Milieu*, Texts and Studies on the Qurʾān 6, Leiden/Boston: Brill 2010: 255-280** · `06/07`, `08ÖN` · Hicaz okuryazarlık kısıtı. **[KÜNYE TAMAMLANDI — K-097]** *(Yazarın kendi academia.edu yüklemesi başlığı ve 255-280 aralığını birebir doğruluyor; `01` A9'daki Heidemann künyesiyle aynı cilt olduğu da böylece bağlandı — bkz. C.1 #7.)* `[DOĞRULANMADI — metin]`
- **Stewart, Devin J., "Approaches to the Investigation of Speech Genres in the Qurʾan", *Journal of Qurʾanic Studies* 24/1 (Şubat 2022): 1-45**, DOI `10.3366/jqs.2022.0489` · `04b` · Kur'an önceki türleri dönüştürüyor. **[KÜNYE TAMAMLANDI — K-097]** *(ScienceOpen kaydı: yazar, başlık, cilt/sayı, sayfa ve DOI birebir; öz de alındı. **İçerik hâlâ okunmadı** — K-090 gereği künye düzeltmek içerik doğrulamak değildir.)* `[DOĞRULANMADI — metin]` **⚠ K-105: kalem artık bu makaleye BAĞLI DEĞİL.** Aynı iddia aynı yazarın Klar cildindeki bölümünden birinci elden kuruldu; bu satır bir **künye borcu** olarak durur, katsayı borcu değil.
- **Stewart, Devin J., "Introductory Oaths and the Question of Composite Surahs", in Marianna Klar (ed.), *Structural Dividers in the Qurʾan*, Routledge 2021: 267-337** (70 s.) · `04b` · **✅ BAŞTAN SONA BİRİNCİ ELDEN OKUNDU (K-105).** Elimizdeki Klar cildinin 8. bölümü; aranan *JQS* 24/1 (2022) temin edilemeyince alternatif olarak bulundu. **Kalemin çekirdeğini Stewart'ın kendi cümlesiyle veriyor** (s. 285: yeminler *"açıkça… kuhhān tarafından icra edilen kehanet konuşması türünden alır"*) ve dönüşüm ayağını Bell aktarımıyla (s. 274). **İki ihtiyat kaydı:** Stewart'ın kendi **döngüsellik uyarısı** (kâhin metinlerinin bir kısmı Kur'an'ı taklit ediyor olabilir, ss. 285-286, 288) ve **Blachère'in muhalefeti** (s. 274). Ayrıntı `04b` C'de. **Bu bölüm sayesinde "Tür dönüşümü" kalemi A sınıfından çıktı ve arşivde A sınıfı sıfıra indi.**
- **Stewart, Devin J., "Speech Genres and Interpretation of the Qurʾan", *Religions* 12/7 (2021): 529**, DOI `10.3390/rel12070529`, MDPI, açık erişim CC BY · `04b` · **✅ BİRİNCİ ELDEN OKUNDU (K-099).** Tür listesinin kaynağı (s. 11); İslam öncesi kâhin repertuvarı İbn Hişâm'ın *Sîre*'siyle (ss. 12, 14); **Stewart'ın kendi ihtiyat kaydı** (s. 28): İslamî gelenek kâhin icraları hakkında *"sınırlı malzeme muhafaza eder"*, boşluklar Yunan ve eski Yakın Doğu geleneklerinden dolduruluyor. **DİKKAT: arşivin `04b`'de andığı makale bu DEĞİL** — o *JQS* 24/1 (2022), hâlâ okunmadı. Arşivin alıntısı bu metinde **bulunamadı**.
- **Stewart, Devin** (`mubīn`) · `03b` · Sinai'nin dayandığı itiraz. **[künye eksik]**
- **Sycz** · `03` · Âzar türetme zincirinin bir halkası. **[künye eksik]**
- **Tamer, Georges (ed.), *Die Koranhermeneutik von Günter Lüling*, De Gruyter 2019 (JCIT 9)** · `03`, `03b` · Erlangen 2015 konferansı cildi; Tamer'in hükmü ("richtungsweisend war" ama öneriler "phantasievoll überzogen"); pre-İslamî Hıristiyan-Arap edebiyatının "genauso wenig belegt" olması.
- **Tesei, Tommaso, *The Syriac Legend of Alexander's Gate: Apocalypticism at the Crossroads of Byzantium and Iran*, Oxford Studies in Late Antiquity, Oxford University Press, 19 Ekim 2023. ISBN 9780197646878 (hardback) / 9780197646908. DOI 10.1093/oso/9780197646878.001.0001** · `03`, `11e` · Neṣḥānā'nın 6. yy çekirdeği; 940 AG enterpolasyonu; **demir + tunç ayırt edici ayrıntısı**. *Sayfa numaraları `[DOĞRULANMADI]`; 4-10. bölümlerin gövdesi okunmadı.*
- **Tesei, "'And they Ask you about Dhū-l-Qarnayn'. A Minimalist Answer", *Rivista degli Studi Orientali*, Anno n.s. XCVIII/4 (2025): 43-50. DOI 10.19272/202503804005** · `03`, `03c`, `11e` · **Bir geri çekilme değil, bağımlılığın savunulması** (`11e` A3: `03`'ün D9 maddesi yanlış). *Gövde metni `[DOĞRULANMADI]`.*
- **Tesei, "Some Cosmological Notions from Late Antiquity in Q 18:60-65: The Quran in Light of Its Cultural Context", *Journal of the American Oriental Society* 135/1 (2015): 19-32** · `09` §14.8 · **K-078'in dayanağı.** `mecmaʿu'l-bahreyn`i coğrafi mevki değil kozmolojik kavram olarak okuyor (göksel ve yersel okyanusların buluşması, s. 28); 25:53 · 27:61 · 35:12 · 55:19'u Efrem'in "alt sular tuzlandı, üst sular tatlı kaldı" hattına bağlıyor (s. 28); müfessirlerin tipik coğrafi cevabının Bahr al-Rūm / Bahr Fâris olduğunu kaydediyor (s. 26). **Tam metin açık erişimde okundu; künye PhilPapers + JAOS + academia.edu ile bağımsız teyitli.**
- **Tesei, "The Qurʾān(s) in Context(s)", *Journal Asiatique* 309.2 (2021): 185-202** · `11e` · Sinai'nin Tesei'ye tek atfı.
- **Theodosios, Hacı, *De situ Terrae Sanctae*** (Anastasios I dönemi, 491-518) · `11e` · Kathisma hac itinereri. *Avner: yazar muhtemelen Kutsal Toprakları hiç ziyaret etmemiş.*
- **Theodoros, Petralı** ve **Kyrillos, Skythopolisli, *Vita Theodosii*** · `11e` · Kathisma'nın hagiografik tanıkları; Ikelia ve imparator Markianos.
- **Thomson & Howard-Johnston**, Liverpool UP 1998 · `01` · Sebeos'a atfedilen Ermeni Tarihi. **[künye eksik — başlık yok]**
- **Toriq** · `04b` · *Sarfe*'nin dilsel i'câz'la eşzamanlı rakip olduğu tezi. **[künye eksik]**
- **Townsend** · `03` · Tanhuma 9. yy. **[künye eksik]**
- **Urbach**, *Tarbiz* 40 (1971) · `03c` · `[DOĞRULANMADI]` **[künye eksik — başlık ve sayfa yok]**
- **van Bladel, Kevin, "The Alexander Legend in the Qur'ān 18:83-102" (2008)** · `03`, `11e` · *saryā* / `ḥamiʾa` eşanlamlı denkliği; `ḥāmiya` varyantını hiç tartışmıyor. **[künye eksik — yayın yeri ve sayfa yok]**
- **van Putten, Marijn, "'The Grace of God' as evidence for a written Uthmanic archetype: the importance of shared orthographic idiosyncrasies", *BSOAS* 82/2 (2019): 271-288. DOI `10.1017/S0041977X19000338`. CC BY 4.0** · `00a`, `00b`, `01`, `03c`, `08ÖN` · **K-082'de birinci elden okundu:** 14 el yazması; *niʿmat* Kur'an'da 23 kez geçiyor; imlâ her konumda bütün nüshalarda aynı, **iki istisna dışında (Q 16:114 ve Q 37:57)**; hüküm: tek yazılı arketip, ʿUthmân dönemine (24-34 h.) atıf makul. **Künye tamamlandı.**
- **van Putten, Marijn, "Classical and Modern Standard Arabic", in Christopher Lucas & Stefano Manfredi (eds.), *Arabic and Contact-Induced Change*, 57-82, Berlin: Language Science Press, 2020. DOI `10.5281/zenodo.3744505`. Açık erişim** · `04b` · **K-083'te bulundu ve birinci elden okundu.** Kaynak van Putten'in kendi 2022 kitabının kaynakçasından çıktı (2020a). ss. 69 vd.: Jeffery'nin *"undoubtedly the most copious source"* nitelemesi anılıp reddediliyor; *"the Aramaic vocabulary in the Quran seems not to be Syriac at all"*; örnekler *malakūt · malik · masǧid · zakariyā · mīkāʔīl*; tarihleme ölçütleri *bəḡaḏkəp̄aṯ* lenisyonunun yokluğu ve senkopun korunması. **Arşivin kaydı doğru çıktı; K-082'nin "kaynak bulunamadı" hükmü ÇÜRÜTÜLDÜ ve dondurma önerisi geri çekildi.**
- **van Putten, Marijn, *Quranic Arabic: From its Hijazi Origins to its Classical Reading Traditions*, Studies in Semitic Languages and Linguistics 106, Leiden: Brill, 2022. ISBN 978-90-04-50624-4 (basılı) / 978-90-04-50625-1 (e-kitap). DOI `10.1163/9789004506251`. Açık erişim, CC BY-NC-ND 4.0** · `01`, `04b` · **K-083'te birinci elden okundu** (374 s.; Faik OAPEN'den temin etti). Kafiye tablosu §5.2; izoglos tabloları §4.17 (12 satır) ve §5.14 (13 satır); Ferrâ kaydı §5.2. **Arşivin özeti iki yerde düzeltildi** (sayılar ve "hepsi" nitelemesi), çekirdek hüküm dayandı.
- **van Putten, Marijn, "Hamzah in the Quranic Consonantal Text", *Orientalia* n.s. 87 (2018)** · `04b` · Kafiye kanıtının birincil kaynağı; 2022 kitabı buraya gönderiyor. **K-083'te künyelendi, kendisi okunmadı.**
- **Villeneuve, "La résistance aux cultes bétyliques", s. 227-228** · `03EK` · Dye'ın maddî yokluk iddiasının tek dayanağı. `[DOĞRULANMADI]` **[künye eksik]**
- **von Rad** · `11b`, `11d` · Gök kubbesinin sertliğe dövülmesi (İşa 42:5, Mez 136:6). **[künye eksik]**
- **Wallace, Daniel B., "Errors in the Greek Text Behind Modern Translations?", bible.org** · `11c` · Lk 23:45 varyant tanıkları.
- **Wansbrough, John, *Quranic Studies* (1977)** · `00a`, `00b`, `01` · Kanonik versiyon h. 3./m. 9. yy'dan erken değil; "sectarian milieu" Mezopotamya'da. *Birinci elden alıntı `[DOĞRULANMADI]`.*
- **Watt, W. Montgomery, *Muhammad: Prophet and Statesman*, Oxford University Press, 1961 — "Was Muhammad a prophet?", ss. 237-240** · `06/07` · **K-084'te birinci elden okundu** (Faik temin etti). Yaratıcı muhayyilenin üç aday kaynağı, Hitler örneğiyle doğruluk garantisinin reddi, Kur'an'da adıyla bir sağlamsızlık tespiti, teolojik bitiriş. **Arşivin C.1 düzeltmesi doğrulandı.** *(İkinci alıntı — "sağlam bilim bu iddianın kabul edilmesini gerektirir" — bu sayfalarda **yok**; doğrulanmamış kalıyor.)* **[künye eksik — yıl, yayıncı yok]**
- **Watt** · `06/07` · Medine Sahifesi'nin otantikliği; Garanik'in tarihselliği. **[künye eksik]**
- **Weil** · `06/07` · Patolojik açıklama zinciri. **[künye eksik]**
- **Welch** · `01`, `06/07` · Fudge'a göre Shoemaker'ca çarpıtılmış; Garanik gerekçesini "yetersiz" buluyor. **[künye eksik]**
- **Wensinck** · `03` · 19-20. yy oryantalistleri. **[künye eksik]**
- **Whelan**, *JAOS* 118/1 (1998): 6 · `01` · Kitabelerdeki sapmalar sistematik ve retorik. **[künye eksik — başlık yok]**
- **Wilkinson (1977): 214-215** · `11e` · Gürcü Lectionary'sinin tarihlemesi. **[künye eksik]**
- **Witakowski** · `11e` · Zuqnin versiyonundaki farklı özel adlar; Tesei ikna olmuyor. **[künye eksik]**
- **Witztum, Joseph (2011)** · `03` · *Recasting* terimi. **[künye eksik]**
- **Witztum** · `03EK` · Yusuf kıssasının Süryani homiletiğine yakınlığı. **[künye eksik]**
- **Witztum–Rips–Rosenberg**, *Statistical Science* 9/3, 1994 · `04` · Tevrat'ta gizli kodlar. `[DOĞRULANACAK — "şu an hafızadan yazılmıştır"]` **[künye eksik — başlık ve sayfa yok]**
- **Wood (2014)** · `03` · "Orta-batı bölge en az Hıristiyanlaşmış olandı" (Sinai 2024 aktarımıyla). **[künye eksik]**
- **Zadeh, Travis, *Mapping Frontiers Across Medieval Islam*, I.B. Tauris, 2011** · `11e` · Zülkarneyn tarihlemesine dair konumu **tespit edilemedi** `[DOĞRULANMADI]`.
- **Zellentin (2022): 313-387** · `03` · Kur'an peygamber masumiyetini "zikretmez ama uygular". **[künye eksik — eser adı yok]** **[K-051 aday çözümü: Zellentin, *Law Beyond Israel: From the Bible to the Qur'an*, Oxford: OUP, 2022 — künye Goudarzi *JIQSA* 8 (2023) kaynakçasından; sayfa aralığı ve içerik eşleşmesi DOĞRULANMADI, monografi okunmadı]**
- **Zellentin**, in Tamer (ed.), De Gruyter 2019, DOI `10.1515/9783110599176-010`, s. 176, 184, dn. 20 · `03b` · Lüling'in yönteminin döngüselliği; Almanca Wikipedia uyarısı. *`03b` bu künyenin bir özetleyici tarafından "Brill, *The Qur'ān in Its Historical Context 2*, 2018" diye **uydurulduğunu** kaydediyor.*
- **Zunz** · `03` · PRE'nin 8. yy tarihlemesi. **[künye eksik]**
- **Zwettler (1978)** · `06/07` · Parry-Lord'un Arap şiirine uygulanması. **[künye eksik]**

---

## 5 · ETİKETLİ KAYNAKLAR

### 5.1 · `[APOLOJETİK]`

- **Bucaille, Maurice** `[APOLOJETİK]` · `00b`, `03`, `09`, `08ÖN` · "Kan pıhtısı bir çeviri hatasıdır" iddiası (modern-öncesi külliyatın tamamıyla çelişiyor); Hâmân/Viyana yazıtı iddiası (elendi); Buhârî hadisini reddederken kendisiyle çelişmesi. **[künye avı kapatıldı — K-060: modelde kanıt taşımıyor; bibliyografik emek harcanmaz (K-042 simetrisi)]**
- **Khalifa, Rashad** `[APOLOJETİK]` · `00b` · Bilimsel iddia literatürü başlangıç listesinde; "19 kodu" türevleri `00a`'da **D notu** örneği. **[künye avı kapatıldı — K-060: modelde kanıt taşımıyor]**
- **McMillen, S. I., *None of These Diseases* (1963)** `[APOLOJETİK KAYNAK]` · `11EK` · "Sekiz günlük bebekte protrombin zirvede" iddiasının kaynağı; hakemli literatürde karşılığı yok. *Sayfa numarası `[DOĞRULANMADI]`.*
- **Moore, Keith — "Islamic Additions" (Zindani ile ortak, Cidde 1983)** ve ***JIMA* 18 (1986): 15-16** · `09` · Ana Elsevier baskılarında yer almıyor. *(Modern akademik künyesi 4. kategoride de anılıyor; asıl kullanım burada apolojetik iddia zinciri olarak.)*
- **"101 Scientific Facts & Foreknowledge from the Bible"** (raptureforums.com) `[APOLOJETİK KAYNAK — yalnız iddia envanteri için]` · `11c` · Taranan sekiz YA iddiasının kaynağı; hepsi Kova D.
- **creation.com · answersingenesis.org** `[APOLOJETİK KAYNAK]` · `11c` · İddia envanteri.
- **Apolojetik astrofizikçi (Ülker/Orion bağlılığı)** `[APOLOJETİK KAYNAK]` · `11EK` · "Bağlı sanılan bağsız, bağsız sanılan bağlı" — kendi kanadından gelen düzeltme. **[künye eksik — isim verilmemiş]**
- **Adı verilmeyen apolojetik derlemeler** · `01` F/3, F/4, F/8 · Raqqada/Kayrevan C14-kolofon iddiası; Arizona/Zürich/Oxford üçlü tablo; Kudüs 32 h. · P. Nessana 77 · Hâricî sikkesi 75 h. · Şam Emevî Camii 86-87 h. — hepsi tek apolojetik kaynak, `[DOĞRULANMADI]`.

### 5.2 · `[POLEMİK]`

- **WikiIslam** `[POLEMİK]` · `03` · Karga/PRE paralelliğinin yön sorununu kendisi de kabul ediyor.
- **Zwemer (1921)** `[POLEMİK]` · `06/07` · *Ümmî* = "gentile". **[künye eksik — eser adı yok]**
- **Adı verilmeyen polemik site** · `09` · Galenos'un "kemik etten önce" cümlesinin okunduğu tek kaynak — **K-071: alıntı birincil metinle doğrulandı** (*De sem.* I 10,13); site artık yük taşımıyor.
- **Karşı-literatür** `[polemik]` · `00b` · Bilimsel iddia literatürüne karşı kanat, başlangıç listesinde. **[künye eksik]**

### 5.3 · Kaynak politikasına aykırı olduğu için elenenler

- **Wikipedia** · `03` (D10), `03b`, `11e` · Kaynak politikasına aykırı; Âzar maddesinde etimolojik türetme bulunmadığı doğrulandı; Almanca Lüling maddesi hakkında Zellentin'in uyarısı; mīmrō'nun 9. yy yazması iddiası `[DOĞRULANMADI]`.
- **Grokipedia** · `11e` · Neṣḥānā yazma listesi; "yapay zekâ üretimi bir kaynaktır, tek başına kullanılmamalı".
- **biblehub.com** · `11c` · "SBLGNT 2010 Luka 17:36'yı içerir" bilgisi **yanlış**; yerel birincil dosyayla düzeltildi.
- **inters.org** (editör yorumu) · `11b` · Bellarmine'e atfedilen Mez 92/103 künyeleri; iki bağımsız nüshada teyit edilemedi.
- **Textkit forum tartışması** · `11d` · Metzger'in Lk 23:45 değerlendirmesinin aktarıldığı ikincil kanal.
- **catenabible** · `11c` · Klasik yorumcu katenası (Ambrosius, Augustinus, Kyrillos, Theophylaktos).
- **almuslih.org · academia.edu · ResearchGate · MDPI · De Gruyter · BBAW · archive.org · dokumen.pub · Perseus · el.wikisource** · `03b`, `11d`, `11e` · Tarama ve tam metin erişim kanalları.
- **Persée · OpenEdition** · `03b` · **`robots.txt` ile engelli**; Fransızca resepsiyon taraması bu iki kanal olmadan eksik sayılır.

---

# BÖLÜM B — `[DOĞRULANMADI]` KONSOLİDE LİSTESİ

**Kapsam:** 22 dosyadaki bütün `[DOĞRULANMADI]`, `[DOĞRULANACAK]`, "erişilemedi", "açık uç" ve "temin edilemedi" kayıtları. **Durum** sütunu: `AÇIK` = hâlâ doğrulanmamış · `KAPANDI` = sonraki bir turda çözüldü · `SAHTE/YANLIŞ` = kaynağın kendisi geçersiz çıktı.

## B.1 · `01-ham-veri-metin-tarihi.md` — F bölümü ve açık iş

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 1 | Déroche'un Aralık 2015 radyokarbon çekincesi | Hiçbir yayın künyesi yok | Yok — metne girmedi | AÇIK |
| 2 | Mustafa Shah (SOAS) beyanı | Künye yok | Yok | AÇIK |
| 3 | Raqqada/Kayrevan nüshalarında C14-kolofon uyumsuzluğu | Birincil kaynak yok; yalnız apolojetik sitede | Yok | AÇIK |
| 4 | Arizona/Zürich/Oxford üçlü C14 karşılaştırma tablosu | Yalnız apolojetik derlemede | D1 cevabının ("laboratuvar tutarsızlığı") dayanağı — kalem metne girmedi | AÇIK |
| 5 | Tübingen yaprak bazlı sonuçlar (23/28/37) | Corpus Coranicum'da doğrulanamadı | Yok | AÇIK |
| 6 | Semerkant/Taşkent C14 verisi | **Atıf karışıklığı** — hangi sonuç hangi nesneye ait belirsiz | Yok | AÇIK |
| 7 | Kıbrıs 29 h. Sure 112 kitabesi | **Çelişkili** — akademik çalışma 65 h. öncesine tarihli kitabe kaydetmiyor | Yok | AÇIK |
| 8 | Kudüs 32 h. · P. Nessana 77 · Hâricî sikkesi 75 h. · Şam Emevî Camii 86-87 h. | Hepsi tek apolojetik kaynak | Yok | AÇIK |
| 9 | Little 2025 gövde metni | Yalnız öz düzeyinde erişildi | Yok (alan durumu beyanı) | **KAPANDI (K-050)** — tam metin birinci elden okundu (`01d-little-2025.md`) |
| 10 | Shoemaker, *Creating the Qur'an* böl. 4 tam metni | Erişilemedi | Dolaylı: C1-C6 karşı kanat kalemleri | AÇIK |
| 11 | Wansbrough'dan birinci elden alıntı | Erişilemedi | Yok | AÇIK |
| 12 | Dye'ın kendi metni | Okunmamıştı — "yöntem ihlali sınırında" | **Evet** — `03/05/11` Dye kalemi | **KAPANDI** (`03EK`, Faik'in kütüphane taraması) |
| 13 | Crone/Cook'un *Hagarism*'den açık geri adımı | İmzalı tekzip bulunamadı | Yok | AÇIK |
| 14 | Imbert'in 1. yy grafitilerinde Kur'an alıntı frekansı | Erişilemedi — "en kritik boşluk" | **Evet** — `01` kümesindeki üç grafiti kalemi (+0.15, −0.10, −0.05) | **KAPANDI** (`01b`, `01c`; Faik üç PDF sağladı) |
| 15 | Sadeghi / Corpus Coranicum çevresi (D1 laboratuvar cevabı) | Künye doğrulanamadı | Yok | AÇIK |
| 16 | BnF Arabe 328(c) neden C14'lenmedi | Literatürde açıklama aranmadı (İ-02) | Yok | AÇIK |
| 17 | Parşömen üretimi ↔ yazım gecikmesinin ampirik ölçümü | Ölçülüp ölçülmediği bilinmiyor (İ-03) | **Evet (yapısal)** — "ölçülmeden bütün erken C14 yorumu kalibre edilemez" | AÇIK |

## B.2 · `01b-grafiti-verisi-imbert.md` — §7 hâlâ açık

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 18 | Imbert 2000, *Arabica* 47 | Paywall | **Evet** — `01` grafiti kalemleri | **KAPANDI** (`01c`) |
| 19 | Thesaurus'ta yüzyıl başına **toplam** metin sayısı | Kaynak ayrıştırmamış; oranlar hesaplanamıyor | **Evet** — "peygamber zikri artıyor" iddiası doğrulanamıyor (kalem −0.10) | AÇIK |
| 20 | Suudi Comprehensive Archaeological Survey'deki 1000+ kûfî metin | Henüz incelenmemiş/yayımlanmamış | Yok — "tablo değişebilir" | AÇIK |
| 21 | Qārat Nīṣa'nın toplam metin sayısı | Imbert "birkaç yüz" diyor, kesin sayı vermiyor | **Evet** — yüzde hesabı yapılamadı | AÇIK |

## B.3 · `01c-imbert-2000-kuran-grafiti.md` — §8 hâlâ açık

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 22 | Kuzey Ürdün %8'inin yüzyıllara dağılımı | Imbert paydayı ayrıştırmamış (İ-01 kalanı) | **Evet** — `01` +0.15 kalemi | AÇIK |
| 23 | Imbert'in 2000 sonrası yayınları / Gerlach 2019 bölümü | Aranmadı | Yok | AÇIK |
| 24 | Ters-etki hipotezinin test edilebilirliği | Grafitide erken tarihli olup Kur'an'da geç katmanda görünen bir ibare gerekiyor | **Evet** — `01` −0.05 kalemi | AÇIK |

## B.4 · `03-05-11-icerik-paralelligi.md` — D10 ve H

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 25 | Firestone, *EQ* I: 192-193 "Azar" | Brill paywall | **Evet** — D10 kalemi askıya alınmıştı | **KAPANDI (K-018)** — archive.org taramasından okundu; ters-atıf doğrulandı; yeni kalem **−0.10, derece A** |
| 26 | Wikipedia'nın Âzar maddesi | Kaynak politikasına aykırı; kontrol edildi, **hiçbir etimolojik türetme içermiyor** | Kalem askıya alındı (K-015) | SAHTE/YANLIŞ dayanak |
| 27 | Dye'ın kendi metni (*LCdH* I: 733-846) | Okunmadı; konum yalnız Sinai'nin aktarımıyla biliniyordu | **Evet** — Dye kalemi | **KAPANDI** (`03EK`) |
| 28 | Tesei 2025, "A Minimalist Answer" | Erişilemedi | **Evet** — D9 kalemi (`11e`'ye göre D9 **yanlış** ve silinmeli) | AÇIK (gövde metni) |
| 29 | Q 18:86 kıraat varyantı (`ḥamiʾa`/`ḥāmiya`) hakkında hakemli tartışma | Bulunamadı — "argümanın en test edilebilir ve en az test edilmiş noktası" | **Evet** — Zülkarneyn kalemi | **KAPANDI (K-071)** — Taberî 18:86 tam metni: Medine/Basra *ḥamiʾe* ↔ Kûfe *ḥāmiye*; Kaʿb "kara balçık" ×2 isnad; Taberî'nin tercihi ikisi birden |
| 30 | Neṣḥānā'nın en eski yazmasının (1708) kelime düzeyi argümanlarına etkisi | Literatürde işlenmemiş | **Evet** — Zülkarneyn kalemi | **BÜYÜK ÖLÇÜDE KAPANDI** (`11e`: Zuqnin Vekayinamesi, Vat. Syr. 162, MS 775-776) |
| 31 | Almanca/Fransızca literatür taraması (E maddesi) | Yapılmamıştı | **Evet** — Gilliot (−0.15) ve Gobillot kalemleri buradan çıktı | **KAPANDI** (`03b`) |

## B.5 · `03-05-11-EK-dye-birincil.md` — §9 ve §13

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 32 | Villeneuve, "La résistance aux cultes bétyliques", s. 227-228 | Doğrulanmadı | **Evet** — Dye'ın maddî yokluk iddiasının **tek dayanağı** | AÇIK |
| 33 | Munt, "No Two Religions" | Okunmadı | Yok | AÇIK |
| 34 | Dye, "Demons, Jinns and Figures of Evil" | Doğrulanmadı | Yok | AÇIK |
| 35 | Meyer, "Beyond Syncretism", s. 57 | Doğrulanmadı | Yok (Dye'ın mühtedi-temellük modelinin aktarım kaynağı) | AÇIK |
| 36 | Powers, *Zayd*, s. 117-123 | Doğrulanmadı | Dolaylı — `06/07` "uygun vahiy" kalemi | AÇIK |
| 37 | Dye'ın altı maddelik listesinin 1-4. maddeleri (s. 765-768) | Okunmamıştı | **Evet** — 3. madde (polemik kalıbının aktarımı) "Dye'ın en güçlü ayırt edici ayrıntı kalemi" | **KAPANDI** (EK-2 §10) |
| 38 | Dye'ın kendi çözümü (s. 779 sonrası) | Okunmamıştı | **Evet** — H3+H4 bileşik model teşhisi | **KAPANDI** (EK-2 §12) |
| 39 | "Formation" argümanının test edilebilirliği | Bağımsız ölçüt var mı, yoksa o da yanlışlanamaz mı — açık soru | **Evet** — Dye kalemi | AÇIK |

## B.6 · `03b-almanca-fransizca-tarama.md` — 11 kalem

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 40 | Lawson'ın Gallez incelemesi (*JAOS* 133/3, 2013: 557-559) | Künye doğrulandı, **metni okunamadı** | Yok — Gallez'i marjinal sayma gerekçesi Lawson değil | AÇIK |
| 41 | Lüling'in kendi kitapları | Okunmadı; sözleri yalnız Zellentin'in lafzî alıntıları üzerinden | Yok (kalem 0.00) | AÇIK |
| 42 | de Prémare, *Aux origines du Coran* (2004) | Okunmadı | Yok | AÇIK |
| 43 | de Prémare, "Processus de constitution" | Yalnız Sinai'nin atıfları üzerinden | Yok | AÇIK |
| 44 | Gilliot'un tezine **hakemli çürütme** | Bulunamadı; Sinai'nin `mubīn`/`qeryānā` itirazları Gilliot'u adıyla hedef almıyor — "onları Gilliot'a uygulamak bizim çıkarımımız" | **Evet** — Gilliot kalemi −0.15 | **KAPANDI (K-018)** — Griffith 2013 (~21-23, dn. 45/47/50), Shoemaker 2022 (269 n.15, 286 n.9), Böwering 2008: 80 |
| 45 | Gobillot'nun akademik resepsiyonu | Hiç bulunamadı | **Evet** — puanlanmama kararı | **KAPANDI (K-018)** — resepsiyon **sıfır**; karar doğrulandı |
| 46 | Neuwirth, *Koranforschung — eine politische Philologie?* (2014) | Künye doğrulandı, **içerik okunmadı** | Yok | AÇIK |
| 47 | Kropp 2015 | Yalnız Sinai'nin aktarımı üzerinden | Yok | AÇIK |
| 48 | Inârah'ı eleştiren akademisyen adları | Bulunamadı — "reddedildi denmiyor; akademik tartışmaya girdiğine dair kanıt bulunamadı deniyor" | Yok | AÇIK |
| 49 | Prémare-Dye ilişkisi | **Persée ve OpenEdition `robots.txt` ile engelli** | Yok | AÇIK |
| 50 | Sinai 2014 Part II | Okunmadı | Dolaylı — `01` B5/B6 | AÇIK |

## B.7 · `03c-kirmizi-takim.md` — §8

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| ~~51~~ | **Zahniser** (Klar ed. cildinde böl. 4), ss. 134 ve 137 | **ÇÜRÜTÜLDÜ (K-090)** — cildin tamamı okundu; alıntı ne o sayfalarda, ne bölümde, ne ciltte var | **Evet** — D6'nın tek dayanağıydı; paralellik kaleminin tavanı | **KAPANDI (olumsuz)** |
| 52 | C2'nin nüsha iddiası (Yeruşalmi + Kahire Genizası + Münih 95) | Doğrulanamadı | **Evet** — C2 kalemi; ayrıca `03c`'ye göre C2 "savunma kırıcı", `L_j`'ye katkı vermez | AÇIK |
| 53 | Urbach, *Tarbiz* 40 (1971) | Doğrulanamadı | Yok | AÇIK |
| 54 | Ṣanʿāʾ 1 alt metninin sure 19 kapsamı | Test edilmemişti | **Evet** — Dye kalemi | **KAPANDI (K-018)** — folyo 22A-23B, Sure 19:1-~74 **var**; kalem −0.30 → −0.20 |
| 55 | Apocalypse of Abraham'ın kesin tarihi | Doğrulanamadı | Dolaylı — kova 4 → kova 3 kararı | AÇIK |

## B.8 · `04-sayisal-on-kayit.md` — §2 `[DOĞRULANACAK]`

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 56 | Witztum–Rips–Rosenberg, *Statistical Science* 9/3 (1994) | **"Şu an hafızadan yazılmıştır"** — dosyanın kendi kaydı | Yok — emsal; sayısal kalem 0.00 | AÇIK (deney sonrası doğrulanacaktı) |
| 57 | McKay–Bar-Natan–Bar-Hillel–Kalai, *Statistical Science* 14/2 (1999) | Aynı | Yok | AÇIK |

## B.9 · `04b-dilsel-yapi.md` — H · açık uçlar

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 58 | Sadeghi'nin yönteminin kendi tasarımıyla test edilmesi | Yapılmadı — "bizim ölçümümüz onu çürütmez" | **Evet** — stilometri kalemi 0.00 | AÇIK |
| 59 | Kermani, *Gott ist schön* | Doğrudan erişilemedi; Stewart'ın tanıtımı üzerinden | Yok — karşı-modelin en güçlü hâli | AÇIK |
| 60 | Jeffery'nin madde sayısı (318) | Yalnız Kerr'in beyanı | Yok | AÇIK |
| 61 | Mingana'nın yüzde dağılımı | Doğrulanamadı — **"kullanılmamalı"** | Yok | AÇIK |
| 62 | Kur'an'ın kelime sayısı (Kerr: "3.000-7.000") | Standart bir sayı yok | **Evet** — ödünç kelime oranı %6-10 gibi geniş aralıkta | **KAPANDI (K-071)** — QAC/Dukes konvansiyonuyla 77.430; sayı imlâ/tanım bağımlı, konvansiyon notuyla |
| 63 | `arbml/ashaar` korpusunun dönem etiketleri | Kaynakta verilmiş, **bağımsız doğrulanmadı** | **Evet** — stilometri kontrol korpusu (C/D karşılaştırması) | **KAPANDI (K-071, kalıcı çekinceyle)** — HF kartı: kaynak aldiwan.net, 14 etiket, doğrulama beyanı yok |

## B.10 · `06-07-biyografik-imkanlar.md` — I · açık uçlar

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 64 | Watt, *Muhammad: Prophet and Statesman*, s. 237-240 | Okunmadı | **Evet** — C.1'deki "Watt saf H5 savunucusu değil" düzeltmesi buna bağlı | AÇIK |
| 65 | "Creative imagination" kavramının ontolojik statüsü | Belirlenmedi | **Evet** — belirlenmeden Watt'tan H5'e destek çıkarılamaz | AÇIK |
| 66 | *Kitâbü'l-Ayn*'ın `ummī` maddesi | Elde edilemedi | **Evet** — "dogmalaşmanın tarihlendirilmesi için **en yüksek değerli tek veri noktası**"; ümmî kalemi 0.00 | **KISMEN (K-071)** — dijital nüshada `أمم` maddesi okundu: **`ummī` tanımı yok**; en erken tanımlar Zeccâc/İbn Sîde hattında; tenkitli neşir teyidi insan-adımı |
| 67 | "17 okuryazar Kureyşli" rakamı | Birincil kaynaktan doğrulanmadı; hem apolojetik hem polemik literatürde dolaşıyor | Yok | AÇIK |
| 68 | Muallakaların beyit sayıları | Hiçbir güvenilir kaynaktan alınamadı | **Evet** — kapasite argümanının niceliksel tarafı (Međedović kalemi −0.35) | AÇIK |
| 69 | Aleyhte/lehte pasaj sayımı | **Yapılmadı** | **Evet** — H maddesindeki yanlışlama koşulu; "uygun vahiy" kalemi −0.25 | AÇIK |
| 70 | Rodinson'un Fransızca orijinal yılı (1960 vs 1961); Rodinson ve Watt alıntılarının sayfa numaraları | Çelişkili / ikincil kaynaklardan | Yok | AÇIK |

## B.11 · `09-bilimsel-temalar-embriyoloji.md` — §8 ve §13

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 71 | Galenos'un "kemik etten önce" cümlesi — *De Lacy* CMG V 3,1 (1992), ss. 92-103 | Yalnız `[polemik]` bir siteden okundu; edisyon temin edilemedi | **Evet** — embriyoloji kalemi **−0.30**; dosyanın kendi ifadesiyle **"en kritik tek noktası"**. *(Musallam'ın dört-dönem özeti bundan bağımsız ve sağlam.)* | **KAPANDI (K-071)** — birincil okuma: dört dönem I 9,2-10 (ss. 93+95) + *"flesh… on and around all the bones"* I 10,13 (s. 101); bölüm I.9→I.10 düzeltildi |
| 72 | İbn Sînâ, *Kânûn* c. 2 s. 558 | Arapça metin okunmadı | **Evet** — Musallam'ın "Arap bilimi Galenik evreleri Kur'ânî terimlerle adlandırdı" tezinin **tek doğrudan dayanağı** | AÇIK |
| 73 | Zemahşerî'nin 86:7 "kemik ve sinir erkekten" kaydının isnadı | Rivayet mi aktarım mı belirsiz | Dolaylı — Talmud paralelinin gücü | AÇIK |
| 74 | İbn Mes'ûd kıraatindeki `ʿaẓman wa-ʿaṣaban`'ın tarikleri; şâzz mı | Kıraat literatüründe kontrol edilmedi | Dolaylı | AÇIK |
| 75 | `و ت د` sözlük maddesi | **Veritabanı hatası** — alınamadı | **Evet** — 78:7 izostazi iddiasının **tek olası dilsel dayanağı test edilemedi** | **KAPANDI (K-071, negatif bulgu)** — tüm sözlük hattı okundu: kazık/tesbit; Zemahşerî "evtâdü'l-arz"ı **mecaz** başlığında verir; derinlik/kök anlamı yok |
| 76 | `mūsiʿūn` için **pozitif** gramer hükmü | Sîbeveyhi/Ferrâ/Zeccâc'da aranmadı; tespit yalnız **yokluk delili** | **Evet** — 51:47 Kova C ataması | AÇIK |
| 77 | Karşılaştırmalı kontrol (protokolün başka metinlere uygulanması) | Yapılmamıştı | **Evet** — `L₀₉`'un savunulabilirliği | **KAPANDI** (2026-08-25; `11`, `11EK`, `11b`, `11c`, `11d`) |

## B.12 · `11-simetri-kontrolu-sentez.md` — §9 ve §10

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 78 | Râzî denetimi — kozmolojik anlam verirken kaynağını felsefe/heyet olarak gösteriyor mu? | Yapılmadı (İ-06) | **Evet** — "09'un kilit adımını doğrudan sınar"; kozmoloji kalemi −0.30 | **KAPANDI (K-071; cevap EVET)** — 21:32-34 tam metin: "rasatlarla sabit", ×2 "felâsife ve ashâb-ı hey'e", İbn Sînâ adıyla; karşı yön: "göklerin sıfatları ancak haberle bilinir" |
| 79 | Anaksimandros'un desteksiz yer fikrinin 7. yy Hicaz'ına Süryanice bir aracıyla ulaştığı | Belgelenemedi (*Placita*'nın Arapçası 9. yy, Kustâ b. Lûkâ) | **Evet** — bu tema için (b) hükmü **BELİRSİZ** bırakıldı | AÇIK |
| 80 | Q 13:2 / 31:10 (`bi-ghayri ʿamadin tarawnahā`) | Protokole **hiç sokulmadı** (İ-07) | **Evet** — `L₀₉` eksik | **KISMEN (K-071)** — ilk koşum: Taberî+Kurtubî+Beğavî-atfen+sözlük; GEÇİCİ ön-kilit (iki kavil de dönem-içi; İbn Abbâs: direkler Kaf dağında); katsayı etkisi SIFIR (mevcut kozmoloji kalemi kapsar) |
| 81 | Her kalem için belirsizlik bandı ön-kaydı | Post-hoc yapıldı (K-011) | **Evet** — 26 kalemin bandı | KISMEN KAPANDI (`08ÖN`, İ-05) — ama **post-hoc kusuru duruyor** |
| 82 | Kırmızı takım geçişi (`11EK`, `11b`, `11c`) | Yapılmadı (İ-08) | **Evet (dolaylı)** — üç dosya **yayına hazır sayılmaz** | AÇIK |
| 83 | Mezmur 104:5'in Galileo davasında kullanıldığı | 1616 nitelendiriciler raporu, Index kararnamesi, Bellarmine sertifikası ve *Christina'ya Mektup*'ta **geçmiyor**; ismen anılan tek pasaj Vaiz 1:5 | Yok — negatif bulgu olarak kaydedildi | AÇIK (negatif bulgu) |
| 84 | "Calvin / Mezmur 93" alıntısı | **SAHTE** — Edward Rosen uydurma olduğunu gösterdi; kaynağı F. W. Farrar'ın hatalı hafızası | Yok — **"bu projede kullanılmayacak"** | **SAHTE** |

## B.13 · `11-EK-tanah-simetri-kontrolu.md` — 9 kalem

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 85 | Yonah ibn Cenah, *Kitāb al-Uṣūl / Sefer HaShorashim* | Sefaria'da yok; dijital nüsha bulunamadı | Yok — **hiçbir ibn Cenah görüşü kullanılmadı** | AÇIK |
| 86 | Radak, *Sefer HaShorashim*'in İbranice kök maddeleri (`חוג`, `בלם`, `נבך`, `עדן`, `גרע`) | Sefaria'da yalnız Giriş + Aramice Ek + Sonuç | **Evet** — kova atamaları (İşa 40:22 → C vb.) | AÇIK |
| 87 | Saadia Gaon'un Eyüp ve İşaya tefsirleri (Judeo-Arapça) | Sefaria'da yalnız Tora üzerine olanlar var | Yok — o ayetlerde Saadia görüşü verilmedi | AÇIK |
| 88 | Menahem ben Saruq'un `ענין תוכן` kategori teriminin kesin kuvveti | Tek maddeden kesinleşmiyor | Dolaylı — Eyüp 26:7 kilidi | AÇIK (belirsizlik metinde işaretlendi) |
| 89 | Dunash ben Labrat'ın `בלימה = מישור` görüşünün birincil metni | Yalnız Raşi'nin aktarımıyla | Yok — "Raşi'nin Dunash'a atfettiği görüş" biçiminde verildi | AÇIK |
| 90 | McMillen, *None of These Diseases* (1963) protrombin cümlesinin sayfa numarası | Birincil metin görülmedi; alıntı ikincil kaynaklarda dolaşıyor | Yok — Yar 17:12 → Kova D | AÇIK |
| 91 | Andrew ve ark. (1987), *Blood* 70(1):165 | **Yayıncı 403 döndürdü**; gün-gün sayısal değerler alınamadı | Yok — yerine doğrulanabilen iki veri kullanıldı | AÇIK |
| 92 | Eyüp üzerine "Raşi" şerhinin bütünüyle Raşi'ye ait olup olmadığı | Akademik literatürde tartışmalı; **çözülmedi** | Dolaylı — Eyüp 26:7, 36:27, 38:16, 38:31 kilitleri "Raşi'ye atfedilen" statüsünde | AÇIK |
| 93 | Anaksimandros tanıklığının metin geleneği (*De Caelo* 295b10) | Yunanca birincil metin görülmedi; tercüme ikincil kaynaktan | Dolaylı — Eyüp 26:7'nin A değil **B** alması | AÇIK |

## B.14 · `11b-tanah-karsi-yon-ayetler.md` — 8 kalem

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 94 | Bellarmine'in Mez 92/103 (Vulgata) = MT 93:1/104:5 atıfları | Bir ikincil kaynağın editör yorumunda; mektubun iki bağımsız nüshasında bulunamadı | Yok | AÇIK |
| 95 | Ramban'ın Yeşu 10:12-13 hakkındaki sözü | Ramban Yeşu'ya şerh yazmamış; başka eserinde de bulunamadı | Yok | AÇIK |
| 96 | Saadia Gaon'un rakia hakkındaki **kendi** sözleri | Sefaria'da boş döndü; yalnız İbn Ezra'nın aktarımıyla — **ikinci el** | Dolaylı — Yar 1:6-8 → A′ | AÇIK |
| 97 | Menahem ben Saruq, *Maḥberet*, `רקע` maddesi | Sefaria'daki *Machberet Menachem* kısmî | Dolaylı | AÇIK |
| 98 | Yonah ibn Cenah'ın *Kitāb al-Uṣūl*'ü **birincil olarak** | Yalnız Radak'ın (`כתב רבי יונה`) ve İbn Ezra'nın aktarımlarıyla | Yok | AÇIK |
| 99 | Rabbenu Avraham ben ha-Rambam, *Ma'amar*'ın bölüm/sayfa numarası | Alıntı ikincil kaynaktan; birincil metin doğrulanmadı | Yok | AÇIK |
| 100 | Talmud metin varyantı `ונצחו חכמי אומות העולם` | Rambam'ın alıntısında var; Sefaria'nın Vilna tabanlı Pesahim 94b metninde yok (tam daf tarandı) | Yok — "Rambam farklı bir metin geleneğinden alıntılıyor" | AÇIK |
| 101 | Sefaria'da boş dönen şerhler (Raşi → Lev 11:5-6, Mez 104:5, 1 Sam 2:8, 2 Kr 7:2; İbn Ezra → Lev 11:6, Eyüp 9:6, 1 Sam 2:8; Ralbag → Yar 30:37; Sforno → Lev 11:6) | Çekilemedi | Dolaylı — "yokluk kanıtı olarak değil, çekilemedi olarak kaydedilir" | AÇIK |

## B.15 · `11c-yeni-ahit-simetri.md` — 9 kalem

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 102 | Origenes'in İbr 11:3 üzerine **doğrudan** yorumu | Arandı, **bulunamadı**; konum yalnız *De Princ.* II.1.4'ten dolaylı çıkarıldı | Dolaylı — A1 kilidi | AÇIK |
| 103 | Origenes, *Comm. in Matthaeum Series* 134 (GCS 38) | Birincil metne erişilemedi; **analize dahil edilmedi** | Yok | AÇIK |
| 104 | PG sütun numaraları (Khrysostomos *In Heb.* Hom. XXII = PG 63; *In Matt.* Hom. LXXXVIII = PG 58) | Doğrulanmadı; NPNF çevirileri kullanıldı | Yok | AÇIK |
| 105 | Basileios, *Hexaemeron* Yunanca aslı (PG 29) | Yalnız NPNF çevirisi görüldü | Yok | AÇIK |
| 106 | Metzger, *A Textual Commentary* | Kitaba erişilmedi; **sayfa numarası verilmiyor** | Dolaylı — Lk 23:45 → B′ | AÇIK |
| 107 | Moulton-Milligan, s. 195 | Wallace'ın atfı; doğrudan görülmedi `[MODERN SÖZLÜK]` | Yok | AÇIK |
| 108 | Peşitta, Vetus Latina, Kıptîce okumaları (İbr 11:3, 2Pt 3:10) | Yalnız Vulgata doğrulandı | Yok | AÇIK |
| 109 | Theodoretos, Ambrosius, Isidoros, Nyssalı Gregorios'un bu ayetler üzerine yorumları | **Taranmadı** | Yok | AÇIK |
| 110 | Iulius Africanus fragman numarasının CSEL/GCS karşılığı; "ay güneşin karşısındayken…" cümlesinin **editoryal glos** olma ihtimali | Karşılaştırılmadı; tartışmaya girilmedi | Dolaylı — `11` §7.2'nin ("dönemin okuru fark eder miydi?") ana dayanağı | AÇIK |
| — | biblehub.com'un "SBLGNT 2010 Lk 17:36'yı içerir" bilgisi | Yerel birincil dosyayla **yanlışlandı** | Yok | **YANLIŞ — düzeltildi** |

## B.16 · `11d-donem-taramasi.md` — F · 15 kalem

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 111 | Platon, *Phaidon* 108e-110b | **Perseus robots.txt engeli**, el.wikisource cache-only, jtauber metni 70d'de kesiliyor. "Öncelikli doğrulama gerekiyor" | Dolaylı — küresellik maddesi | AÇIK |
| 112 | Homeros, *Odysseia* 15.329 (`σιδήρεον οὐρανὸν ἵκει`) Yunanca ibaresi | İngilizce (Murray) doğru konumda doğrulandı; Yunanca görülmedi | Dolaylı — katı gök | AÇIK |
| 113 | *Enuma Eliş* IV.135-140 satır numaraları | Dalley çevirisi doğrulandı, satır numaraları doğrulanmadı | Dolaylı | AÇIK |
| 114 | Aetius / ps.-Plutarkhos, *Placita* V.12 (Empedokles, DK 31 A81) | Çeviri metni doğrulandı, **bölüm numarası doğrulanmadı** | Dolaylı — maternal impression | AÇIK |
| 115 | Soranos, *Gynaecia* I.39 kitap/bölüm numarası | Alıntı (Temkin) doğrulandı; künye bağımsız doğrulanmadı | **Evet** — "dönemin ortak yanlışı" kategorisinin en temiz örneği (Kategori C) | AÇIK |
| 116 | Epikuros, *Herodotos'a Mektup* § 45 (= D.L. X.45) | Yalnız modernleştirilmiş bir uyarlama görüldü; Bailey çevirisi veya Yunanca görülmedi | Yok | AÇIK |
| 117 | Origenes'in tutulma/dolunay pasajının tam künyesi | İçerik ikincil kaynaktan doğrulandı; *Comm. in Matthaeum*'daki bölüm numarası doğrulanmadı | Dolaylı | AÇIK |
| 118 | Aten'e Büyük İlahi'de "gökteki Nil" satırı | "Yeraltındaki Nil" doğrulandı (ANET 227-230); ötekisi doğrulanmadı | Yok | AÇIK |
| 119 | Kleomedes'in Eratosthenes anlatısının kitap/bölüm künyesi; 250.000 vs 252.000 stadia | Doğrulanmadı | Yok | AÇIK |
| 120 | Theophrastos'un su döngüsü üzerine **herhangi bir** pasajı | Hiçbir doğrulanabilir künye bulunamadı — **"bu atıf kullanılmamalı"** | Yok | AÇIK — kullanım yasağı |
| 121 | Empedokles DK 31 B105 (`αἷμα περικάρδιον`) Yunancası | Doğrulanmadı | Yok — yerine Kritias (*De Anima* 405b) kullanıldı | AÇIK |
| 122 | Edwin Smith Papirüsü'nün kan/damar içeriği | Doğrulanmadı | Yok — Ebers doğrulandı | AÇIK |
| 123 | Aristoteles, *De Caelo* 295b10-16'nın **tam** Yunanca metni | Burnet'in aktardığı ilk cümle doğrulandı; pasajın tamamı görülmedi | Dolaylı | AÇIK |
| 124 | Metzger'in Lk 23:45 apparatus'unun elyazması listesi (𝔓⁷⁵, ℵ, B vs.) | NA/UBS apparatus'undan **doğrudan kontrol edilmeli** | Dolaylı — Lk 23:45 → B′ | AÇIK |
| 125 | Pythagorasçılara küresellik atfı | **Kasıtlı olarak listede** — modern akademi atfı sorguluyor; MÖ 400 öncesi kanıt yok | Yok — **"kullanılmamalıdır"** | AÇIK — kullanım yasağı |

## B.17 · `11e-tesei-kathisma.md` — 13 kalem

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 126 | Tesei 2025'in gövde metni (*RSO* XCVIII/4: 43-50) | Yalnız öz (academia.edu + LibraWeb); **preprint indirilemedi** | **Evet** — Zülkarneyn kalemi −0.15 ve D9'un silinmesi | AÇIK — "en yüksek getiri/maliyet oranı" |
| 127 | Debié 2024'ün kendisi | Yalnız Jouanno'nun BMCR incelemesi üzerinden | **Evet** — yön testi | AÇIK |
| 128 | Tesei 2023 kitabının **sayfa numaraları** | Çevrimiçi tam metin kopyası; bölüm düzeyinde konumlandırıldı | Dolaylı | AÇIK |
| 129 | Tesei 2023'ün 4-10. bölümlerinin gövdesi, Ek 1 ve Ek 2 | Okunmadı; Iustinianos bağlamı yalnız Giriş özetinden | Dolaylı | AÇIK |
| 130 | Tesei 2023'e yayımlanmış hakemli itiraz | Bulunamadı — **Semantic Scholar ve OpenAlex atıf API'leri kota nedeniyle çalışmadı**; "bu yokluk kanıtı değil" | **Evet** — yön testinin sağlamlığı | AÇIK |
| 131 | Travis Zadeh'in Zülkarneyn/Neṣḥānā tarihlemesine dair konumu | *Mapping Frontiers* okunmadı; itirazına dair iz bulunamadı — dört itirazcıdan **yalnız Zadeh** tespit edilemedi | Dolaylı | AÇIK |
| 132 | Debié'nin Tesei'ye açık bir cevabı olup olmadığı | Bilinmiyor; BMCR incelemesi Tesei'den hiç söz etmiyor | Dolaylı — "bağımsız yakınsama" denemiyor | AÇIK |
| 133 | Tbilisi A-144'ün ve içindeki Yeremya Kıraati'nin **tarihi**; Dorival'in "Maryam" bölümünün künyesi | Bulunamadı (Sinai yayın öncesi taslağa erişmiş) | **Evet** — Kathisma kalemi −0.05; **"Kathisma kaleminin en test edilebilir ve hâlâ en az test edilmiş noktası"** | **KAPANDI (K-071)** — Dye'ın kendi metni (Hypertextuality s. 12, dn. 51-52): yazma **10. yy** (Mravalt'avi tanığı); kıraat tarihi Dye'ın hükmüyle *"most probably first decades of the 7th c."*; van Esbroeck 1972/1975. Yanlışlayıcı tetiklenmedi; kova 2 kalır. *(Dorival künyesi hâlâ açık — yayın öncesiydi.)* |
| 134 | Corpus Coranicum'un Q 18:86 varyant kaydı | Sayfa **JavaScript gerektirdiği için erişilemedi** | **Evet** — Zülkarneyn kalemi | **KAPANDI (K-071, #29 üzerinden)** — varyant Taberî 18:86 birincil tanıklığıyla belgelendi; CC kaydına ayrıca gerek kalmadı |
| 135 | Neṣḥānā'nın Budge'daki beş yazmasının şahmarkları | Tesei vermiyor; Grokipedia listesi **yapay zekâ üretimi**, bağımsız doğrulanmadı | Dolaylı | AÇIK |
| 136 | Mīmrō'nun (Alexanderlied) en eski yazmasının 9. yy olduğu | Wikipedia'dan; şahmark görülmedi | Dolaylı | AÇIK |
| 137 | Avner, IAA Reports 69'un 2-9. bölümleri | Okunmadı; 11. bölümün özetine dayanıldı | Dolaylı — Kathisma yön testi | AÇIK |
| 138 | Dye'ın 2012 ve 2023 metinlerinin kendileri | ~~Okunmadı~~ **İKİSİ DE BİRİNCİ ELDEN OKUNDU** (2023: K-047 · 2012: K-086, Faik temin etti) | **Evet** — Dye kalemi (−0.15) | **TAM KAPANDI (K-086)** — 2023 K-047'de tam okundu (`EK2`); 2012 (*Partage du sacré*) açık |

## B.18 · `08-10-sentez.md` ve `12-arsiv-karar-kaydi.md` — kalan engelli kaynaklar

| # | Ne doğrulanamadı | Neden | Katsayı bağı | Durum |
|---|---|---|---|---|
| 139 | Persée / OpenEdition erişimi | `robots.txt` engeli — "Fransızca resepsiyon taraması bu iki kanal olmadan **eksik sayılmalı**" | Dolaylı — Gilliot/Gobillot resepsiyonu | AÇIK |
| 140 | Hilali 2017, *The Sanaa Palimpsest* — folyo 22-23 kapsamı | Erişilemedi (İ-13) | **Evet** — `03/05/11` F.6'daki dördüncü zayıflık (kodeksin "okul alıştırması" olduğu tezi) | AÇIK |
| 141 | Cellard, *JNES* 80/1 (2021) — Ṣanʿāʾ kuruluş rekonstrüksiyonu | ~~Paywall (İ-14)~~ **Faik temin etti, birinci elden okundu (K-085)** | Dolaylı — Ṣanʿāʾ 1 | **KAPANDI** |
| 142 | el-Maktaba eş-Şarkıyye'deki 40 folyonun alt metni | **Literatürde yok** — yayımlanmamış (İ-15) | Yok | AÇIK |

---

## B.19 · SAYIM

| | Sayı |
|---|---|
| **Toplam numaralı kalem** | **142** (+1 numarasız düzeltme: biblehub.com) |
| **Hâlâ AÇIK** | **126** → **125** → **123** → **115** *(K-068/K-069: #82/#69 · **K-071: #29, #134, #62, #63, #71, #75, #78, #133** — 2026-08-26)* |
| **Sonradan KAPANDI** | **13 → 14 → 16 → 24 numaralı kalem** (+#82 K-068 · +#69 K-069 · **+8 K-071: #29/#134 · #62 · #63 · #71 · #75 · #78 · #133**) |
| **KISMEN kapandı** | **5** (#81 bant ön-kaydı · #138 Dye-2023 ayağı, K-047 · #115 Soranos künyesi, K-070 · **#66 Ayn `ummī` — dijital nüshada madde yok, K-071** · **#80 Q 13:2 — GEÇİCİ ön-kilit, K-071**) |
| **Kaynağın kendisi SAHTE/YANLIŞ çıktı → çözüldü** | **2** (#84 Calvin/Mez 93 alıntısı · #26 Wikipedia'nın Âzar maddesi) |
| Kullanım yasağı konmuş kalem | **3** (#120 Theophrastos su döngüsü · #125 Pythagorasçı küresellik · #61 Mingana yüzde dağılımı) |
| **Bir katsayıya doğrudan dayanan AÇIK kalem** | **35** → **34 tam + 1 kısmen** → **31 tam + 2 kısmen** → **21 tam + 4 kısmen** → **20 tam + 4 kısmen** → **16 tam + 3 kısmen** *(**K-095 DÜZELTMESİ:** sayaç K-084'te donmuştu; sonraki dört karar dört kalem kapattı ve hiçbiri buraya işlenmedi — `138` K-086 · `144` K-087 · `28`/`126` K-088 · `51` K-090. Kalan tam: `17` `19` `21` `22` `24` `32` `39` `52` `58` `68` `72` `76` `86` `127` `130` `140`; kalan kısmen: `115` `66` `80`.)* *(K-081 iki kalem ekledi → 23; K-083 van Putten'i kapattı → 22; K-084 `64`/`65`i kapattı → 20. **K-085 numara düzeltmesi:** K-081'in açtığı kalemler `141`/`142` diye numaralanmıştı ama bu numaralar Cellard ve el-Maktaba eş-Şarkıyye tarafından zaten kullanılıyordu; **`143` ve `144`** oldular.)* *(K-071, 2026-08-26: 8 numaralı kalem kapandı; #66/#80 kısmene indi; "en kritik" üçlü kapandı)* |

### Kapanan kalemler (13)

| # | Kalem | Nerede kapandı |
|---|---|---|
| 12 · 27 | Dye'ın kendi metni (*LCdH* I) — aynı mesele, iki dosyada kayıtlı | `03EK` — Faik'in kütüphane taraması |
| 14 | Imbert'in grafiti verisi — "en kritik boşluk" | `01b` — Faik üç PDF sağladı |
| 18 | Imbert 2000, *Arabica* 47 | `01c` |
| 30 | Neṣḥānā yazma geleneği ("en eski yazma 1708" çekincesi) | `11e` — Zuqnin Vekayinamesi (**büyük ölçüde**) |
| 31 | Almanca/Fransızca literatür taraması (`03` E maddesi) | `03b` |
| 37 | Dye'ın altı maddelik listesinin 1-4. maddeleri | `03EK` EK-2 §10 |
| 38 | Dye'ın kendi çözümü (s. 779 sonrası) | `03EK` EK-2 §12 |
| 77 | Karşılaştırmalı kontrol (Tanah / Yeni Ahit) | `11` + `11EK` / `11b` / `11c` / `11d` |
| **25** | **Firestone, *EQ* I: 192-193 "Azar"** | **K-018** — archive.org; ters-atıf doğrulandı |
| **44** | **Gilliot'un resepsiyonu** | **K-018** — Griffith 2013, Shoemaker 2022, Böwering 2008 |
| **45** | **Gobillot'nun resepsiyonu** | **K-018** — resepsiyon **sıfır**; karar doğrulandı |
| **54** | **Ṣanʿāʾ 1'in sure 19 kapsamı** | **K-018** — folyo 22A-23B, Sure 19:1-~74 **var** |
| **9** | **Little 2025 Part 1 gövdesi** | **K-050** — tam metin birinci elden (`01d`) |
| **82** | **Kırmızı takım geçişi (`11EK`/`11b`/`11c`)** | **K-068** — dört dosya geçti (13 dahil) |
| **69** | **Aleyhte/lehte pasaj sayımı** | **K-069** — `06-07` §H.1; koşul tetiklenmedi |
| **29 · 134** | **Q 18:86 kıraat varyantı (iki dosyada)** | **K-071** — Taberî 18:86 tam metin (tafsir.app); Medine/Basra *ḥamiʾe* ↔ Kûfe *ḥāmiye*; Taberî'nin tercihi ikisi birden |
| **62** | **Kur'an'ın kelime sayısı** | **K-071** — QAC/Dukes 77.430 (konvansiyon notuyla) |
| **63** | **`ashaar` dönem etiketleri** | **K-071** — HF kartı: aldiwan.net, 14 etiket, doğrulama beyanı yok (kalıcı çekince) |
| **71** | **Galenos "kemik önce, et üzerine/çevresine"** | **K-071** — CMG V 3,1 birincil: dört dönem I 9,2-10 + *"flesh… on and around all the bones"* I 10,13 (s. 101) |
| **75** | **`و ت د` sözlük maddesi** | **K-071** — tüm sözlük hattı: kazık/tesbit; Zemahşerî "evtâd"ı mecaz başlığında; derinlik anlamı yok |
| **78** | **Râzî denetimi (İ-06)** | **K-071** — 21:32-34 tam metin: rasat + "felâsife ve ashâb-ı hey'e" ×2 + İbn Sînâ adıyla; cevap EVET |
| **133** | **Tbilisi A-144'ün tarihi** | **K-071** — Dye, Hypertextuality s. 12: yazma 10. yy; kıraat "most probably" erken 7. yy; van Esbroeck 1972/1975 |

> **Arşiv K-018'de dört kalemin kapandığını kaydediyor** (Firestone · Gilliot · Gobillot · Ṣanʿāʾ 1). Bu derleme, proje boyunca **toplam on üç kalemin** (on iki ayrı meselenin) kapandığını gösteriyor; K-018'in dördü bunların sonuncusu ve tek turda kapanan en büyük grup.

### Katsayıya doğrudan dayanan **AÇIK** kalemler *(K-095 sonrası: **16 tam + 3 kısmen**)*

> **BAYATLIK DÜZELTMESİ (K-095) — beşinci vaka.** Aşağıdaki liste K-084'te yazıldı ve dört karar boyunca güncellenmedi. Kapananlar üstü çizili gösteriliyor; **sayaç artık 16 tam + 3 kısmen.** Sebep, K-089'un teşhis ettiği hatanın aynısı: kapatan kararlar B.20 temin listesini güncelledi ama B.19 sayacına dokunmadı. *(Önceki dört vaka: K-072 web altbilgisi · K-075 sentez raporu sayımı · K-084 Ek portal okuma sayfası · K-092 `12d` satır yerleri.)*

`17` parşömen↔yazım gecikmesi · `19` Thesaurus taban oranı · `21` Qārat Nīṣa toplam metin sayısı · `22` Kuzey Ürdün %8'in yüzyıllara dağılımı · `24` ters-etki hipotezinin testi · ~~`28`/`126`~~ **KAPANDI (K-088)** — Tesei 2025 birinci elden okundu · `32` Villeneuve 227-228 · `39` "formation"ın test edilebilirliği · ~~`51`~~ **KAPANDI (K-090)** — cildin 419 sayfası tarandı, alıntı yok · `52` C2'nin nüsha iddiası · `58` Sadeghi'nin yönteminin sınanması · ~~`64`~~ ~~`65`~~ **KAPANDI (K-084)** · `68` Muallaka beyit sayıları · `72` İbn Sînâ *Kânûn* c.2 s.558 · `76` `mūsiʿūn` için pozitif gramer hükmü · `86` Radak *Sefer HaShorashim* kök maddeleri · `127` Debié 2024'ün kendisi · `130` Tesei 2023'e hakemli itiraz *(K-070 hızlı taraması: 2026-08 itibarıyla hakemli itiraz bulunamadı; izlemede)* · ~~`138`~~ **KAPANDI (K-086)** — Dye 2012 birinci elden okundu · `140` Hilali 2017'nin folyo kapsamı · ~~**`143`**~~ **KAPANDI (K-083)** — van Putten 2019 · 2020 · 2022 üçü de künyelendi ve üçü de birinci elden okundu *(K-085 numara düzeltmesi: bu kalem K-081'de yanlışlıkla `141` diye açılmıştı, oysa `141` Cellard'ındı; `143` oldu)* · ~~**`144`**~~ **KAPANDI (K-087)** — Sidky, *JIQSA* 5/1 (2020): 133-210 birinci elden okundu *(bu kalem listede `142` diye yazılmıştı; K-085'in numara düzeltmesi metne işlenmemişti, **K-095'te düzeltildi**)*

**K-070'te bu listeden çıkanlar:** ~~`82`~~ kırmızı takım geçişi → **KAPANDI (K-068)** · ~~`69`~~ aleyhte/lehte pasaj sayımı → **KAPANDI (K-069, `06-07` §H.1)** · `115` Soranos *Gyn.* I.39 künyesi → **KISMEN** (kitap.bölüm akademik ikincil ile teyit: Open University OpenLearn, *Gynecology* 1.39.1 = Kıbrıs tiranı/heykel pasajı; Temkin baskısının sayfası hâlâ birinci elden görülmedi)

**K-071'de bu listeden çıkanlar:** ~~`29`/`134`~~ · ~~`62`~~ · ~~`63`~~ · ~~`71`~~ · ~~`75`~~ · ~~`78`~~ · ~~`133`~~ → **KAPANDI** (ayrıntı: kalem tabloları + K-071) · `66` *Kitâbü'l-Ayn* `ummī` → **KISMEN** (dijital nüshada madde yok; tenkitli neşir teyidi insan-adımı) · `80` Q 13:2/31:10 → **KISMEN** (ilk koşum + GEÇİCİ ön-kilit; katsayı etkisi sıfır)

*(`28`/`126` aynı kaynağın iki dosyadaki kaydıdır; sayılar numaralı kalemleri sayar. **Güncel: 16 tam + 3 kısmen** [kısmen: `115` · `66` · `80`] — K-095. Hesap: 21 (K-071) + 2 (K-081: `143` van Putten, `144` Sidky) − 1 (K-083: `143` okundu) − 2 (K-084: `64`, `65`) = 20 → −1 (K-086: `138`, kısmen listesinden) − 1 (K-087: `144`) − 2 (K-088: `28`, `126`) − 1 (K-090: `51`) = **16 tam + 3 kısmen**.)*

**Üç kalem dosyaların kendisi tarafından "en kritik" ilan edilmişti — üçü de K-071'de kapandı:**
- ~~`71`~~ — Galenos'un "kemik etten önce" cümlesi · `09`: *"Dosyanın en kritik tek noktası budur."* → **KAPANDI** (birincil, I 10,13)
- ~~`133`~~ — Tbilisi A-144'ün tarihi · `11e`: *"Kathisma kaleminin en test edilebilir ve hâlâ en az test edilmiş noktası."* → **KAPANDI** (Dye'ın kendi metni)
- ~~`29`/`134`~~ — Q 18:86 kıraat varyantı · `03`: *"Argümanın en test edilebilir ve en az test edilmiş noktası."* → **KAPANDI** (Taberî birincil)


## B.20 · TEMİN LİSTESİ (K-083, Faik'in isteğiyle)

> **Güncelleme (K-084):** Watt satırı listeden **çıktı** — Faik temin etti, okundu, `64` ve `65` kapandı. Öncelikli sıra beşe indi.
>
> **Güncelleme (K-085):** Cellard okundu (`141` kapandı) ve **Hilali'nin önceliği düştü**.
>
> **Güncelleme (K-086):** **Dye 2012 okundu, `138` tam kapandı.**
>
> **Güncelleme (K-087):** **Sidky okundu, `144` kapandı.**
>
> **Güncelleme (K-088):** **Tesei 2025 okundu, `28` ve `126` kapandı.**
>
> **Güncelleme (K-089):** Son kalemin hedefi netleşti: cildin tamamı değil, **Zahniser'in 4. bölümü (ss. 92-140)**.
>
> **Güncelleme (K-090):** Faik cildin tamamını temin etti; alıntı **çürütüldü** ve `51` kapandı.
>
> **Güncelleme (K-093):** Dye'ın kanonlaşma bölümü (LCdH I: 847-918) **okundu ve listeden çıktı**. Kalan iki kalem: Goudarzi gövdesi · Sinai ss. 71-119.
>
> **Güncelleme (K-092) — LİSTE YENİDEN DOLDU, ve sebebi öğretici.** Liste yalnız `[DOĞRULANMADI]` işaretli kalemleri sayıyordu; **`12d` §3'teki kısmî okumaların eksik kısımları buraya hiç girmemişti.** Üç gerçek eksik eklendi:
>
> | Eser | Neden önemli | Erişim |
> |---|---|---|
> | **Goudarzi, "The Eucharist in the Qurʾan", *ICMR* 34/2 (2023): 113-133** — gövde metni | **Aciliyeti azaldı (K-094):** Faik'in yüklediği dosya yine yalnız ss. 113-114'tü, ama o iki sayfa K-033'ün gerekçesini düzeltmeye yetti. Gövde, Efkaristiya okumasının gerekçesini birinci elden değerlendirmek için hâlâ gerekli | `ÜCRETLİ` · açık erişim kopya **yok** (K-035'te dört kanal denendi) |
> | **Sinai, "Processes of Literary Growth and Editorial Expansion", ss. 71-119** | "Ekleme ölçütleri" (K-040 Bulgu 8); elde yalnız ss. 69-70 var | `KÜTÜPHANE` · yazar deposu |
>
> **Güncelleme (K-097) — LİSTE ÜÇÜNCÜ KEZ DOLDU, bu sefer Faik'in kararıyla.** İ-68 (bant kuralı) için üçüncü yol seçildi: bantları genişletmek yerine **dört kaynağı okuyup kuralı düşürmek**. Dördünün de künyesi eksikti; K-097'de tespit edildi. **Erişim yolları aşağıda; içeriklerin hiçbiri henüz okunmadı, dolayısıyla dört kalem hâlâ A sınıfında.**
>
> | Eser | Hangi kalem | Künye | Erişim |
> |---|---|---|---|
> | ~~**Stein, Peter, "Literacy in Pre-Islamic Arabia"**, Brill 2010: 255-280~~ | Okuryazarlık (Stein) **+0.10** | ✅ tam | **✅ TEMİN EDİLDİ VE OKUNDU (K-099).** Kalem **A sınıfından çıktı**, ama okuma **kalemin aleyhine** bir bulgu verdi; katsayı önerisi (+0.10 → +0.05) Faik'te (İ-71) |
> | ~~**Aziz, Hasan, "Did Prophet Mohammad (PBUH) have epilepsy?"**, *Epilepsy & Behavior* 103A (2020), no. 106654~~ | Patolojik model elendi **+0.10** | ✅ tam | **✅ TEMİN EDİLDİ VE OKUNDU (K-101).** Makale **açık erişim** çıktı (CC BY-NC-ND); "ücretli" notu yanlıştı. Kalem **A sınıfından çıktı**, katsayı oynatılmadı, gerekçesi düzeltildi |
> | **Stewart, Devin J., "Approaches to the Investigation of Speech Genres in the Qurʾan"**, *JQS* 24/1 (2022): 1-45 | Tür dönüşümü **−0.10** (birinci ayak) | ✅ tam · DOI `10.3366/jqs.2022.0489` | **HÂLÂ AÇIK, ve tek başına kalan öncelikli kalem.** Edinburgh UP ücretli. *(K-099: Faik'in yüklediği Stewart makalesi bu değil, aynı yazarın *Religions* 12/7 (2021): 529 çalışmasıydı; o okundu ama kalemi kapatmaz.)* |
> | ~~**Flowers, Adam, "Reconsidering Qurʾanic Genre"**, *JQS* **20.2** (2018): 19-46~~ | Tür dönüşümü **−0.10** (ikinci ayak) | ✅ tam | **✅ TEMİN EDİLDİ VE OKUNDU (K-098).** Sayı numarası **20.2** olarak kapandı. **Kalem kapanmadı** — yükü taşıyan Stewart ayağı hâlâ açık |
> | **Foley 2005 / *SCHS* c. 3-4 ve c. 6** | Međedović **−0.35** | ❌ aday var, teyit yok | En zoru. Foley adayı Wiley'de ücretli; asıl birincil, Harvard UP'nin basılı *Serbo-Croatian Heroic Songs* ciltleri (1974 ve 1980). **Not: bu kalemin bandı zaten K-061'in muaf tuttuğu kayıtlı bantlardan; okunamazsa da kural onu kapsamayabilir** |
>
> **Öncelik sırası (K-101 sonrası, İKİ kaldı):** **Stewart *JQS* 24/1 (2022)** *("Tür dönüşümü" kaleminin **yükü burada**; Flowers yalnız "çok türlü" ayağını verdi)* → **Foley / *SCHS*** *(en zoru, ama K-095'e göre en az gerekli olanı: Međedović'in bandı K-061 muafiyetinde ve sayısal fark çıkmıyor)*.

**Ne işe yarar.** Yukarıdaki B.19 sayımı *hangi kalemlerin açık olduğunu* söyler. Bu bölüm *ne temin edilmesi gerektiğini* söyler: eser adı, hangi kaleme dokunduğu, erişim yolu ve maliyet sınıfı. Sıra, **katsayı etkisi ile erişim kolaylığının çarpımına** göredir.

**Maliyet sınıfları:** `ÜCRETSİZ` tek tık · `ÖDÜNÇ` archive.org hesabıyla · `ÜCRETLİ` makale/kitap satın alma · `KÜTÜPHANE` kurum erişimi ya da kütüphaneler arası ödünç · `DİJİTAL` açık dijital külliyat, aranması gerek.

### Öncelikli altı

| # | Eser | Dokunduğu kalem | Erişim |
|---|---|---|---|
| ~~**`126`/`28`**~~ | ~~Tesei 2025~~ **KAPANDI (K-088)** — Faik temin etti (yazar preprint'i), birinci elden okundu | — | — |
| ~~**`144`**~~ | ~~Sidky 2020~~ **KAPANDI (K-087)** — Faik temin etti, birinci elden okundu | — | — |
| **`140`** | **Hilali, Asma, *The Sanaa Palimpsest*, Oxford UP, 2017** — folyo 22-23 kapsamı | ~~F.6 zayıflık (iii)~~ **ÖNCELİĞİ DÜŞTÜ (K-085):** tezi bağımsız iki kaynak (Déroche, Cellard) reddetti; kalem hüküm için gerekli değil, yalnız kayıt bütünlüğü için açık | `KÜTÜPHANE` · `ÜCRETLİ` |
| ~~**`51`**~~ | ~~Zahniser bölümü~~ **KAPANDI (K-090)** — Faik cildin tamamını temin etti; **alıntı çürütüldü** | — | — |
| ~~**`138`**~~ | ~~Dye 2012~~ **KAPANDI (K-086)** — Faik temin etti, birinci elden okundu | — | — |

### İkinci sıra

| # | Eser | Dokunduğu kalem | Erişim |
|---|---|---|---|
| **`32`** | **Villeneuve, "La résistance aux cultes bétyliques…", ss. 227-228** *(künye eksik: cilt, editör, yıl yok)* | Dye'ın maddî yokluk iddiasının **tek dayanağı** | Önce **künye tespiti**, sonra `KÜTÜPHANE` |
| **`72`** | **İbn Sînâ, *el-Kânûn fi't-tıbb*, c. 2, s. 558** (Arapça metin) | Musallam'ın "Arap tıbbı Galenik evreleri Kur'ânî terimlerle adlandırdı" tezinin **tek doğrudan dayanağı** | `DİJİTAL` (Arapça külliyatlarda aranabilir) |
| **`115`** | **Soranos, *Gynaecia*, Temkin çevirisi** — I.39'un basılı sayfa numarası | Kategori C'nin en temiz örneği ("dönemin ortak yanlışı") | `KÜTÜPHANE` (Johns Hopkins baskısı) |
| **`66`** | **Halîl b. Ahmed, *Kitâbü'l-Ayn*** — basılı tenkitli baskı, `ummī` maddesi *(dijital nüshada madde yok, K-071)* | Ümmî kalemi; "dogmalaşmanın tarihlenmesi için en yüksek değerli tek veri noktası" | `KÜTÜPHANE` · `DİJİTAL` (başka nüsha) |
| **`86`** | **Radak (David Kimhi), *Sefer HaShorashim*** — `חוג` · `בלם` · `נבך` · `עדן` · `גרע` kök maddeleri *(Sefaria'da yalnız giriş ve ek var)* | `11b`/`11EK` kova atamaları | `DİJİTAL` (HebrewBooks ve benzeri) |
| **`—`** | **Yonah ibn Cenah, *Kitāb al-Uṣūl / Sefer HaShorashim*** | Protokolün istediği sözlük; **hiçbir görüşü kullanılamadı** | `DİJİTAL` |
| **`127`** | **Debié, Muriel, *Alexandre le Grand en syriaque*, Les Belles Lettres, 2024, 656 s. ISBN 9782251454900** *(şu an yalnız Jouanno'nun BMCR incelemesi üzerinden biliniyor)* | `11e` yön testi | `ÜCRETLİ` (pahalı) · `KÜTÜPHANE` |
| **`68`** | **Muallakât'ın tenkitli bir baskısı** — beyit sayıları için | Kapasite argümanının niceliksel tarafı (Međedović kalemi **−0.35**) | `DİJİTAL` |
| **`76`** | **Sîbeveyhi · Ferrâ · Zeccâc** — `mūsiʿūn` için **pozitif** gramer hükmü aranacak | 51:47'nin kova ataması | `DİJİTAL` (tefsir ve gramer külliyatları) |
| **`—`** | **van Putten, "Hamzah in the Quranic Consonantal Text", *Orientalia* n.s. 87 (2018)** | Kafiye kanıtının birincil kaynağı (K-083'te künyelendi) | `KÜTÜPHANE` · yazar deposu |

### Listeye girmeyenler

B.19'daki şu kalemler **temin işi değil, araştırma işidir** ve satın almayla kapanmaz: `17` (parşömen gecikmesinin ampirik ölçümü) · `19` `21` `22` (Imbert'in paydaları) · `24` (ters-etki testinin tasarımı) · `39` (Dye'ın "formation" argümanının test edilebilirliği) · `52` (C2'nin nüsha iddiasının denetimi) · `58` (Sadeghi'nin yönteminin kendi tasarımıyla sınanması) · `130` (Tesei 2023'e hakemli itiraz taraması, izlemede) · `80` (Q 13:2 protokol koşumu, kısmen).

> **Yöntem hatırlatması.** Bir dosya elde edildiğinde yol şudur: birinci elden okunur, ne diyorsa yazılır (aleyhe çıkan dahil), künye tamamlanır, `12b` ve `12d` güncellenir, kalemin derecesi yeniden bakılır ve bir K kararı düşülür. Telifli dosyalar `temin/` klasöründe kalır, **yayın paketine girmez**.

---

# BÖLÜM C — DERLEME SIRASINDA FARK EDİLEN KÜNYE TUTARSIZLIKLARI

> Bu bölüm **denetim içindir**. Hiçbiri düzeltilmedi; yalnız kaydedildi. Sıra: ciddiyet.
>
> **12c/K-061 GÜNCELLEMESİ (2026-08-26):** İ-16'nın kapanmasıyla (**18/18**, K-060) bu bölümün bütün kalemleri sonuca bağlandı; aşağıdaki metinler **tarihsel tespit kaydıdır**. Kalem bazında: #1/#3/#7 → K-023 · #2 → K-023 (`03` C3 düzeltildi) · #4 → K-023 (Kiel künyesi tamamlandı) · #5 → K-051 aday çözüm (*Law Beyond Israel*; monografiyle kesinleşir) · #6 → K-023 (bizim tutarsızlığımız değil — kaynaklar ayrışıyor) · #8 → K-042 (tutarsızlık değil; DOI konvansiyonu) · #9 → K-042 (künye kapandı; gövde eşik listesinde) · #10 → K-024 · #11 → K-026 · #12 → K-026 (korpuslar kaynakçaya girdi; **sürüm/erişim tarihi hâlâ açık**) · #13 → K-026 · #14 → K-026 + K-038 · #15 → K-026 (zaten yapılmıştı) · #16 → K-042 (İ-48 K-047'de karara bağlandı) · #17 → K-043 + K-060 · #18 → K-026 (kanonik `kalemler.py`; bantlar **K-061'de** saf mekanik konvansiyona çekildi).

**1 · Dye, *Le Coran des historiens* I — üç dosyada üç farklı sayfa aralığı.**
**ÇÖZÜLDÜ (K-023).** Teşhis kısmen yanlıştı: aynı esere üç künye değil — **Dye'ın LCdH I'de İKİ ayrı bölümü var** (ULB DI-fusion, yazarın kurumsal kaydı; MIDÉO tanıtımı teyit ediyor): XVIII. "Le corpus coranique : contexte et composition" = **733-846** (gövde 735-843), XIX. "Le corpus coranique. Questions autour de sa canonisation" = **847-918**. Yani `01` C7'nin **847-918'i doğruydu** (canonisation bölümü, içerik-provenans argümanı için yerinde) ve `11e`'nin 733-846'sı da doğru. **Tek gerçek hata `03` C3'ün 733-918'i** — iki bölümün aralığını birleştiriyor. `03EK`'in 764-785 / 769-778 okumaları 733-846'nın içinde, tutarlı. Üç dosya da bölüm başlığıyla birlikte düzeltildi.

**2 · Dye'ın Kathisma makalesinin yılı — `03` düzeltilmedi.**
`03` C3: **"Dye 2015"**. `11e` §C4/`[DOĞRULANMADI]` 13: doğrusu **Dye, "Lieux saints communs, partagés ou confisqués…", in Dépret & Dye (éds.), *Partage du sacré*, 2012, 55-121**. `11e` "ikisi de düzeltilmeli" diyor; `03` hâlâ eski künyeyi taşıyor.

**3 · Imbert 2000'in sayfa aralığı iki kez değiştirildi, ikincisi geri alındı — ama `01b` düzeltilmedi.**
İlk tarama **381-390** demiş; `01b` künye notu bunu **384-390** diye "düzeltmiş" ("yazarın kendi künyesi esas alınacak"); `01c` D-2 bu düzeltmeyi geri almış ("PDF'de makale s. 381'de başlıyor, s. 390'da bitiyor. **İlk tarama doğruydu; benim düzeltmem yanlıştı**"). ~~**`01b`'nin başlığındaki yanlış not hâlâ duruyor.**~~ → **K-023'te düzeltildi.** Doğru künye: *Arabica* 47/3 (2000): **381-390**.

**4 · Kiel — proje boyunca yakalanan birinci ters-atıfın kaynağı hâlâ künyesiz.**
`03` C1 ve `03c` §1d yalnız **"Kiel, TheTorah.com"** diyor. **Makale başlığı, tarihi ve URL'si hiçbir dosyada yok.** Bir ters-atıf vakasının kaynak künyesinin eksik kalması, denetlenebilirlik açısından en ciddi boşluktur.

**5 · Zellentin — iki ayrı künye, biri **uydurma olduğu tespit edilmiş**, ikisi arasında bağ kurulmamış.**
`03` C6: **"Zellentin 2022: 313-387"** (eser adı yok, künye eksik). `03b` A: Zellentin'in bölümü **Tamer (ed.), De Gruyter 2019, DOI `10.1515/9783110599176-010`**, s. 176 ve 184. `03b` ayrıca bir özetleyicinin bu bölümü **"Brill, *The Qur'ān in Its Historical Context 2*, 2018" diye künyelediğini ve bunun uydurma olduğunu** kaydediyor. Aynı yazarın iki farklı yayınına mı atıf yapılıyor, yoksa `03`'ün "2022"si de mi hatalı — dosyalardan çıkarılamıyor. **K-051 notu:** Goudarzi *JIQSA* 8 (2023) kaynakçası gerçek bir "Zellentin 2022" veriyor: *Law Beyond Israel* (OUP). `03`'ün atfı büyük olasılıkla bu; doğrulama monografi temin edilince.

**6 · Halîl b. Ahmed'in ölüm tarihi iki dosyada çelişiyor.**
`06/07` I.3: **"ö. ~175/791"** · `09` §9: **"ö. 170/786"**. Aynı kişi. `09` onu "en eski Arapça sözlük" sahibi olarak kullanıyor; `06/07` "dogmalaşma eşiğinin hemen sonrasında yazıyor" diyor — **tarih farkı bu iki kullanımın gerekçesini de etkiler.**

**7 · Sinai, *BSOAS* 77 (2014), Part I — aynı dosyada iki farklı sayfa aralığı.**
**ÇÖZÜLDÜ (K-023).** Künye çelişkisi değilmiş: "I: 5-6" ve "2014 I: 6" **CJO önyayın PDF'inin kendi sayfalaması** ("Bulletin of SOAS, Page 1 of 20"), "I: 273-292" dergi sayfalaması. Aynı makale. Dergi künyesine çevrildi; önyayın s.5-6 ≈ dergi s.277-278 (s.1=273 eşlemesiyle, sayfa sayfa doğrulanmadı).

**8 · Sinai *JIQSA* 2024'ün DOI'si 2023 yılını taşıyor ve sayfa numaraları hesaplanmış.**
Künye: **9/1 (2024): 57-118**, DOI **`10.1515/jiqsa-2023-0013`** — DOI'deki yıl yayın yılıyla uyuşmuyor ("ahead of print"). Ayrıca `11e`, Excursus 1'in **s. 94-109** aralığını "iç sayfa + 56" dönüşümüyle **kendisi hesapladığını** ve "nihai PDF'te teyit edilmeli" dediğini kaydediyor. Yani bu sayfa numaraları **birincil değil, türetilmiş**.

**9 · Tesei 2023'ün hiçbir sayfa numarası yok.**
`11e` gövde metnine "çevrimiçi bir tam metin kopyası üzerinden" eriştiğini, atıfları **bölüm düzeyinde** verdiğini ve "basılı OUP baskısına karşı denetlenmelidir" dediğini kaydediyor. Zülkarneyn kaleminin (−0.15) bütün alıntıları bu durumda.

**10 · Aynı derlemeye iki dosyada iki farklı künye.**
`01` A9: **"Heidemann, *The Qurʾān in Context*, Brill 2010: 166-186"** · `06/07` B.1: **"Stein (*The Qur'ān in Context*, 2010: 255-280)"**. Aynı cilt; birinde yayıncı var, ötekinde yok; **editör adı hiçbirinde yok** ve iki bölüm birbirine bağlanmamış.

**11 · Filon *De opificio mundi* — üç farklı paragraf biçimi.**
`11c`: "**16, 17, 19, 24**" · `11d`: brief'te "16-20" verildiğini, doğrusunun mimar analojisi **§§17-20** + `νοητὸς κόσμος` **§§24-25** olduğunu ve **"*Opif.* 16-25" olarak künyelenmesinin daha güvenli** olduğunu kaydediyor. `11c`'nin biçimi düzeltilmemiş.

**12 · Görev tanımında geçen **Tanzil** korpusu 22 dosyanın hiçbirinde yok.**
Yalnız `DEVIR-NOTU.md`'nin korpus yeniden kurma tablosunda geçiyor. Kaynakçaya **alınmadı** — kural gereği yalnız dosyalarda yazan alınabilir. Aynı durum `api.alquran.cloud` ve "Sefaria API (MAM/Halep)" için de geçerli.

**13 · Al-Jallad & Sidky yalnız DOI ile künyelenmiş.**
`03` D2: **DOI `10.1111/aae.12203`** — başlık, dergi adı, yıl, cilt, sayfa **yok**. Bu kalem `03/05/11` kümesinde **+0.10**'luk "epigrafik sessizlik + tektanrıcılık" kaleminin (derece **A**) iki dayanağından biri. A derece bir kalemin künyesinin bu kadar eksik olması yöntem kuralı 2 ile gerilim içinde.

**14 · Klar iki farklı yayınla anılıyor, ikisi de eksik.**
`03` D6: **"Klar 2020: 134, 137"** (dergi ve başlık yok, `[DOĞRULANMADI]`) · `04b`: **"Klar, *JQS* 19/1 (2017): 102-121"** (başlık yok) · `11e`: "Klar" (künye yok). Üç ayrı bağlamda üç ayrı eksik künye.

**15 · Kırmızı takımın kendi künye denetimi bir kez hatalı çıktı ve `03c` düzeltilmedi.**
`03c` §1d: *"Kiel'in yazısı Kur'an'dan hiç söz etmiyor."* `12` K-015: **"bu yanlış — makale İslamî yazarlardan söz ediyor."** Benzer biçimde `03c` §3d Firestone maddesini **"üç türetme"** diye özetliyor; K-018 bunu düzeltiyor: madde **iki katmanlı** (3 müfessir yorumu + 4 oryantalist türetme) ve Farsça *ātar* türetmesi Yahudi/Hıristiyan malzemesi değil. **`03c` metni her iki noktada da güncellenmemiş.**

**16 · Avner'in Psödo-Matta tarihi kendi kaynağıyla çelişiyor.**
`11e` C4: Avner (IAA Reports 69) Psödo-Matta'yı **"6. yy'a tarihli"** diye veriyor ve **Gijsel & Beyers 1997**'yi kaynak gösteriyor — ama o edisyonun tarihi **7. yy**. `11e` uyarıyı koymuş: "Avner arkeolog, filolog değil; bu detayda ona dayanmamalıyız."

**17 · `00b` §3'ün "başlangıç literatürü" listesindeki isimlerin çoğu proje boyunca hiç tam künye almadı.**
**Déroche · Neuwirth · Reynolds · Motzki · Schoeler · Crone & Cook · Luxenberg · Bucaille · Khalifa** — hiçbiri için yazar+yıl+eser+sayfa dörtlüsü hiçbir dosyada tamamlanmıyor. Dosyanın kendisi "bu liste bir kaynakça değildir" uyarısını taşıyor, ama bu isimler sonraki dosyalarda **künye tamamlanmadan** kullanılmış (örn. Reynolds 2010: 1-2 ve Reynolds 2018: 3 — eser adı yok).

**18 · Katsayı bandı tutarsızlığı (künye değil, ama denetim kalemi).**
"Recasting" kaleminin bandı `03` §F.4'te **[−0.15, +0.15]**, `03c` §7'de **[−0.25, +0.05]**. `08ÖN` ise §2 tablosunun `03/05/11` için **güncel olmadığını** kendisi uyarıyor.

### Korpuslar ve veri kaynakları (K-026'da eklendi — #12)

Bu kalemler yalnız `DEVIR-NOTU.md` §3'ün korpus tablosunda geçiyordu ve kaynakçaya alınmamıştı. Sayısal bloğun **bütün** sonuçları bunlara dayandığı için kaynakçaya giriyorlar:

- **Tanzil Kurʾan Text** (Uthmânî ve simple imlâ) — `tanzil.net`. Sayısal ön-kayıt ve `parse.py` normalizasyonunun tabanı; `surum.py` iki imlâyı karşılaştırıyor.
- **AlQuran Cloud API** — `api.alquran.cloud`. Çapraz kontrol.
- **SBLGNT / MorphGNT** (Yunanca Yeni Ahit) — GitHub. `11c` ve sürüm kontrolü.
- **Westminster Leningrad Codex (WLC)** — `openscriptures/morphhb`, GitHub. Tanah.
- **Miqra ʿal pi ha-Mesorah (MAM/Halep)** — Sefaria API. Tanah sürüm duyarlılığı.
- **Ṣaḥīḥ al-Buḫārī** (Arapça kontrol korpusu) — açık hadis korpusları; `stilo2.py`.
- **`arbml/ashaar`** — klasik Arap şiiri, HuggingFace parquet. Stilometri kontrol korpusu.

**Not:** hiçbirinin sürüm/erişim tarihi dosyalarda kayıtlı değil. Yeniden üretilebilirlik için **sürüm sabitlenmeli** — açık kalem.

---

## C.1 · Proje boyunca kayda geçmiş atıf hataları (tam liste)

Görev tanımı "üç ters-atıf ve bir uydurma künye" diyor. Dosyalarda bulunanlar:

| # | Hata | Nerede yakalandı | Durum |
|---|---|---|---|
| 1 | **Marx & Jocham radyokarbon *eleştirmeni* sanıldı** — ikisi de Corpus Coranicum'un uygulayıcısı ve yöntemin savunucusu | `01` G · **K-003** | Düzeltildi |
| 2 | **Kiel'e Kur'an hakkında yön hükmü atfedildi** — Kiel hükmü açıkça reddediyor ("is difficult to ascertain"); ayrıca kapsam kayması (kelime oyunu *ateş* motifini açıklıyor, *put kırma*yı değil) | `03c` §1d · **K-014 / K-015** | C1 yeniden yazıldı; derece **C** |
| 3 | **Firestone, *EQ* "Azar" maddesi tersine kullanıldı** — dosya "kopyacı isim değiştirmez" demişti; madde baştan sona ödünçleme/bozulma açıklaması veriyor | `03c` §3d · **K-014 / K-018** | Cümle silindi; kalem **ters işaretle** −0.10 (derece A) |
| 4 | **Uydurma künye:** Zellentin'in bölümü bir özetleyici tarafından "Brill, *The Qur'ān in Its Historical Context 2*, 2018" diye künyelendi; PDF'teki DOI bunun **De Gruyter/Tamer 2019** olduğunu gösterdi | `03b` giriş uyarısı | Yakalandı, kullanılmadı |
| 5 | *(Ek)* **Kırmızı takımın kendi ters-atıfı:** "Kiel Kur'an'dan hiç söz etmiyor" iddiası yanlış çıktı | **K-015** | "Kırmızı takım çıktısı da doğrulanmadan uygulanmaz" kuralını doğurdu |
| 6 | *(Ek)* **Sahte alıntı:** "Kim Kopernik'in otoritesini Kutsal Ruh'unkinin üstüne koymaya cüret eder?" (Calvin / Mez 93) — Edward Rosen uydurma olduğunu gösterdi; kaynağı F. W. Farrar'ın hatalı hafızası | `11b` §6a · `11` §10 | **Kullanım yasağı** |
| 7 | *(Ek)* **Yanlış ikincil bilgi:** biblehub.com'un "SBLGNT 2010 Luka 17:36'yı içerir" beyanı | `11c` A4 | Yerel birincil dosyayla düzeltildi |
| 8 | *(Ek)* **Hatalı genelleme:** "grafitilerde Kur'an alıntısı ~sıfır" — site düzeyi gözlemin bölgeler üstü genellemesi | `01c` D-1 | Kalem silindi, yerine üç yeni kalem |
| **9** | *(Ek)* **VAR OLMAYAN ALINTI** — **çözüldü: K-091'de D6 kaynaksız yöntem ilkesi olarak yeniden yazıldı, katsayı değişmedi.** D6'nın tek dayanağı olan *"iki gelenek arasında doğrudan türev bir ilişki kurulmuş değil, varsayılmıştır"* cümlesi, atfedildiği sayfalarda (Zahniser ss. 134, 137) **yok**; s. 134 yapı çözümlemesi, s. 137 dipnot sayfası. Bölümün tamamında da yok (*borrow* 0 · *derivat* 0 · *assume* 0), **cildin 419 sayfasının tamamında da yok** | `03` D6 · **K-090** | **Çürütüldü.** Künye iki kez düzeltilmişti (K-023, K-037) ama içerik hiç sorgulanmamıştı. D6 kararı Faik'te |

---

*Bu belge Yöntem El Kitabı v1.0 §11 (arşiv ve versiyon disiplini) uyarınca üretilmiştir. **Derleme mekaniktir: hiçbir künye tamamlanmamış, düzeltilmemiş veya hafızadan eklenmemiştir.** Eksik künyeler `[künye eksik]`, doğrulanmamış kalemler `[DOĞRULANMADI]` işaretini taşır. Bölüm C'deki tutarsızlıklar **kaydedilmiştir, düzeltilmemiştir** — düzeltme kararı ortak.*
