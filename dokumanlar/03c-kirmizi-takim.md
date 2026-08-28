---
title: "03c · Kırmızı Takım Raporu — `03/05/11` kümesi"
proje: kuran-analizi
bolum: "03-05-11"
tur: kirmizi-takim
durum: hazir
tags: [kume-03-05-11, kirmizi-takim]
frontmatter-karari: K-063
---

# 03c · Kırmızı Takım Raporu — `03/05/11` kümesi

**Tarih:** 2026-08-25 · **Kapsam:** K-009'un tespit ettiği tek kırılganlık noktası
> ## ⚠ SONRADAN DÜZELTİLDİ — bu rapor iki noktada hatalıdır
> Rapor değerli oldu (K-004'ü çürüttü, toplama kuralının süreksizliğini buldu, `+0.20` kalemini haklı olarak eledi) ama **iki iddiası doğrulanmadı ve düzeltildi:**
> - **§1d Kiel:** "Kiel Kur'an'dan hiç söz etmiyor" **yanlış** — makale İslamî yazarlardan söz ediyor (Zerdüşt-İbrahim özdeşleştirmesi). Asıl kusur daha sert ve doğrulandı: **Kiel yön hükmü vermiyor, açıkça reddediyor** (K-015).
> - **§3d Firestone:** "üç türetmenin üçü de Yahudi/Hıristiyan malzemesinden" **yanlış** — madde iki katmanlı (3 müfessir + 4 oryantalist) ve Farsça *ātar* türetmesi Yahudi/Hıristiyan değil. Ayrıca **Firestone Eliʿezer görüşünü benimsemiyor**; kendi alternatifinde (ʿEzer = Terah) baba/hizmetkâr karışıklığı **gerekmiyor**. Raporun "sözlü/bozulmuş aktarımın imzası" çıkarımı Firestone'un *reddettiği* modelde geçerli (K-018).
>
> Çekirdek iddia (D10 bir ters-atıftır) **doğrulandı**. Ayrıntılar `12-arsiv-karar-kaydi.md` K-015 ve K-018'de.

**Yöntem:** dört proje dosyası okundu, `model_durumu.py` alternatif toplama kurallarıyla yeniden koşuldu, on bir künye ağdan doğrulandı.

> **Baş bulgu:** "tek kırılganlık noktası" teşhisinin kendisi büyük ölçüde **toplama kuralının matematiksel bir artefaktı.**

---

## 0 · İKİ DOSYA HATASI

### 0.1 — K-004 gerekçeli bir revizyonu "aritmetik hata" diye geri aldı `[YÜKSEK — DOĞRULANDI]`

`03-05-11-EK-dye-birincil.md` §7, Dye'ın birincil metnini okuduktan sonra üç kalemi **gerekçesiyle** revize etmiş:

| Kalem | EK öncesi | EK sonrası | EK'in gerekçesi |
|---|---|---|---|
| Dye provenans | −0.30 | **−0.45** | tetralemma biçimi + "formation" argümanı |
| Epigrafik sessizlik | +0.25 | **+0.10** | Dye s. 774 dn. 1 asimetriyi zaten kuruyor |
| Sinai karşı-hücumu | +0.20 | **+0.15** | mekanizma yarısı "yanlışlanamazlık" itirazıyla vuruldu |

EK dosyası kendi sonucunu açıkça yazıyor: **`L₀₃₋₀₅₋₁₁ = −0.50` (önce −0.395)**.

**Doğrulama:** EK değerleriyle `kume_L` = **−0.5000** (ham toplam da tesadüfen −0.50; diğer altı kalemin toplamı tam 0.00 olduğu için baskın kalemin ham değerine eşit çıkıyor — K-004'ün yanılmasının sebebi bu).

K-004 bunu "küme, baskın kalemin ham değeriyle toplama girmiş" diye teşhis edip −0.395'e çekti ve **"hesap hatası düzeltmesi — tartışmaya açık değil"** notunu düştü. **Teşhis yanlıştı.** El Kitabı §11 ihlali: gerekçeli üç revizyon gerekçesiz geri alındı.

**Sayısal etki:** küme −0.500, toplam **−0.950**, başabaş önsel **%89.9**. *(K-108 işareti: bu, kırmızı-takım senaryosunun o turdaki hesabıdır, güncel model durumu değil; güncel için `sentez_hesap.py` §1.)*

### 0.2 — Kod ve El Kitabı "H1" etiketini ters kullanıyor `[DÜŞÜK]`
El Kitabı §1: H1 = tek-yazar bilinçli üretim (doğal model). §8.1: pozitif `L` = H6 lehine. Ama `model_durumu.py`'de `uc=="H1"` → bandın **pozitif (H6 lehine)** ucu. Matematik doğru, etiket ters. `H6-ucu` / `doğal-uç` olarak düzeltilmeli.

---

## 1 · "Güçlü paralellikler" = −0.50, derece A

### 1a · Ortak hata yok ama iki kez kullanılıyor — **TUTUYOR**
Dosyanın D5 kalemi: *"Bu, iddianın kanıt gücü üzerinde **tavan** oluşturur."* Tavansa −0.50'nin **içinde** olmalı; ayrıca +0.20'lik bağımsız kalem olarak da sayılıyor. Çift sayım.

### 1b · Kova 4'ün üç şartından biri sağlanmıyor — **TUTUYOR**
El Kitabı §5 kova 4 için mekanizma + ayırt edici ayrıntı + yön testi istiyor. Dosya İbrahim ve Sanhedrin için mekanizmayı **"Makul"** yazıyor — *gösterilmiş* değil. El Kitabı §5: *"Mekanizması gösterilemeyen bağımlılık iddiası B'den yüksek not alamaz."* Kalem **A** ile girilmiş; −0.50 zaten B tavanını (0.45) aşıyor.

### 1c · Bereşit Rabba kaynak değil geç tanık — **TUTUYOR**
Put kırma kompleksi *Jubilees* 12 ve *Apocalypse of Abraham* 1-8'de (MS ilk yüzyıllar) zaten var. Yazılı derleme (400-450) ile motifin dolaşımı arasında 500+ yıl. Bu tanımı gereği **kova 2/3**. Tek kurtarıcı ayrıntı "en büyüğüne sorun" üçlüsü; tek diyalog ayrıntısı kova 4 kurmaya yetmez.

### 1d · Kiel yanlış atfedilmiş — **TUTUYOR** `[YÜKSEK — künye disiplini]`
Dosya C1'i "en sert kalem" ilan edip Kiel'e dayandırıyor (Ur Kasdim kelime oyunu İbranicede çalışır, Arapçada çalışmaz → Kur'an'da türev). **Kiel'in yazısı Kur'an'dan hiç söz etmiyor**; yalnız Yahudi/Hıristiyan kaynakları ve Zerdüştî karşılaştırmaları ele alıyor, motifi Jubilees ve Pseudo-Philo'ya izliyor. "Kur'an'da türev" **bizim çıkarımımız**. Ayrıca kapsam kayması: Ur Kasdim kelime oyunu **ateş/fırın** motifini açıklıyor, **put kırma**yı değil — kalemin baş paralelliği put kırma.

### 1e · Sanhedrin 4:5 beyan edilmiş atıf — **KISMEN TUTUYOR**
Q 5:32 açıkça `katabnā ʿalā banī Isrāʾīla` diyor; beyan edilmiş atıf gizli bağımlılık kanıtı değil (LR ≈ 1). **Ama** ayırt edici olan atıf yapısı değil, **hangi metne** benzediği: Tevrat'a değil 2. yy'lık **rabbinik hukuk vecizesine**. Kalem sıfırlanmaz, zayıflar.
**C2 ayrıca zayıf:** Sefaria'dan alınan vokalize Mişna (Torat Emet) her iki yarıda da **נֶפֶשׁ אַחַת מִיִּשְׂרָאֵל** — kabul edilen metin **partikülarist**; evrensel okuma bir **varyant**. Üstelik C2 pozitif kanıt değil **savunma kırıcı**; savunma kırıcılar `L_j`'ye katkı vermez.

### 1f · Üç paralellik bağımsız mı — **KISMEN**
Kanal olarak **iki hat**: İbrahim + Sanhedrin aynı rabbinik kanal; çamurdan kuş ayrı (Hıristiyan apokrif). Tek kalemde toplamak büyüklük açısından muhafazakâr ama **yapısal olarak agresif** — birleştirme onları kümenin baskın kalemi yapıyor.

### 1g · Aleyhimize bulgu: IGT sanılandan güçlü `[DOĞRULANDI]`
Dosya IGT'yi "~150-175; 6. yy Süryanice yazma" diye kaydetmiş. Güncel değil: **P.Hamb.Graec. 1011**, 4-5. yy Yunanca papirüs, tam olarak **serçelerin canlandırılması** epizodu — Berkes & Nocchi Macedo, *ZPE* 229 (2024): 68-74. İslam öncesi fiilî dolaşım artık **maddî olarak belgeli**. Ama bu **kova 2/3'ü** güçlendirir, kova 4'ü değil.

### Öneri: **−0.50 → −0.30**, bant [−0.55, −0.10], derece **B**
```
−0.50   ham paralellik gücü
+0.10   yöntemin belgelenmiş yanlış-pozitif oranı (13 adaydan 4 elendi, 2'si TERS yönlü)
+0.20   ortak hata yok → kova 4 değil kova 3
−0.10   YENİ: Âzar-tipi türetme hatası + IGT'nin 4-5. yy papirüsü
= −0.30
```
+0.10 ve +0.20 ayrı kalem değil, bu kalemin **kalibrasyon terimleri** — tam ağırlıkla uygulanmalı.

---

## 2 · "Dye: Q19/Kathisma provenans" = −0.30, derece B

### 2a · "Kathisma litürjisi Hicaz'a ulaştı mı?" — **TUTMUYOR, soru yanlış kurulmuş**
Dye bunu iddia etmiyor; tersini söylüyor: Q 19:1-63\* Hicaz'da yazılmadı. *"the simplest and most plausible explanation is that it was written after the conquests – and more precisely: after the conquest of Jerusalem (635 or 638)"*; yazar *"certainly a Christian monk, who 'converted' to the new faith."*

### 2b · İmkân mı kanıtlanmış aktarım mı — **TUTUYOR (sınırlı)**
Dye'ın kendi dili: *"there are strong reasons to believe"*, *"it seems probable"*. Bu **en iyi açıklamaya çıkarım**; Dye zaten böyle sunuyor. Derece B doğru.

### 2c · van Putten/Sidky ile çelişki — **TUTMUYOR, ama yerine daha sert itiraz** `[YÜKSEK]`
van Putten: arketip **24-34 h. / 644-655**. Dye: **635/638 sonrası**. 638 < 644 → **Dye'ın penceresi van Putten'inkinin içinde.** Çelişki yok.
**Ama:** `01` kümesindeki **+0.20**'nin K-001'deki gerekçesi *"H4'ü (kolektif üretim + geç redaksiyon) ciddi biçimde zayıflatır"*. Bu bulgu **Dye'ın H4'ünü zayıflatmıyor** — yalnızca radikal geç-tarihlemeyi (Wansbrough) zayıflatıyor. K-002 ise Dye'ı en güçlü rakip ilan ediyor. Yani **+0.20 sahada olmayan zayıf rakibe karşı puanlanmış** (El Kitabı §12/7 ihlali).
**Yapısal sorun:** iki kalem aynı olguya ters yönde puan alıyor (`01`'de +0.20, `03/05/11`'de −0.30) ama korelasyon indirimi **yalnızca küme içinde** çalışıyor. **Kümeler-arası korelasyon modelde yapısal olarak görünmez.**

### 2d · YENİ: Dye'ın penceresi dar ve test edilebilir — **TUTUYOR**
Dye'ın çözümü Q 19:1-63\*'ün 635/638 sonrası Filistin'de yazılıp 644-655 arketipine girmesini gerektiriyor: **6-18 yıllık pencere** + coğrafi yer değiştirme. Dosyada bu kısıt yok.
**Yanlışlama koşulu:** Q 19:1-63'ün 640 öncesine tarihlenen bir yazmada bulunması. Birmingham (Mingana 1572a, C14 568-645) yaprakları **Q 18:17-31 · 19:91-98 · 20:1-40** taşıyor — hedef aralığın **dışında**. **Ṣanʿāʾ 1 alt metninin sure 19 kapsamı kontrol edilmeli.**

### 2e · Hangi kova? — **TUTUYOR**
Dosya söylemiyor, söyleyemez: Dye'ın argümanı paralellik-bağımlılık şemasına değil **provenans/redaksiyon** şemasına ait. **Protokol boşluğu.**

### Öneri: **−0.30 → −0.40**, bant [−0.65, −0.15], derece B
EK'in −0.45'i gerekçeliydi ama 2d'deki pencere kısıtını ve Sinai'nin açık reddini hesaba katmıyor. Sinai (*JIQSA* 2024): *"I am unpersuaded by Shoemaker and Dye's argument that the Jesus-and-Mary pericope in Sūrah 19 reflects a Palestinian post-conquest milieu."*

---

## 3 · "Aktarım mekanizması + ortak hata YOK" = +0.20 `[EN ŞÜPHELİ — DOĞRULANDI]`

**Dört ayrı gerekçeyle düşmeli.**

### 3a · El Kitabı'nın kendi yasak listesini ihliyor — **TUTUYOR**
§12 yasak **#6: "Karşı kanıt yokluğunu kanıt saymak (cehalet argümanı)."** Kalemin başlığı harfiyen bir yokluk. Yokluk yalnızca P(kanıt bulunurdu | hipotez doğru) yüksekse kanıttır. Yazılı stemmatikte ortak hata beklenir; **sözlü aktarımda beklenmez.** Kalem yalnızca **kimsenin savunmadığı** metin-metin kopya biçimine karşı geçerli.

### 3b · Yanlışlanamazlık, Dye'ın silahı bize dönüyor — **TUTUYOR**
Dye (EK §4): *"Sözlü yayılım hem ispatlanamaz hem yanlışlanamaz bir olgudur, çünkü hiçbir iz bırakmaz."* Dosya bunu Sinai'yi zayıflatmak için kullanıyor; **aynı cümle +0.20'yi de yok ediyor.**
Sinai'nin cevabı dosyada eksik: *"I do not think that the prospects for this type of rejoinder are as unpromising as Dye and Shoemaker make it out to be"* — ve somut mekanizmalar sayıyor: el-Hîre/Busrâ/Necran çıkışlı vaizler ve keşişler, bölgeler-arası Arapça konuşan topluluk teması, senkretizm.

### 3c · Çift sayım — **TUTUYOR**
D5 zaten "tavan" diyor. Tavan bir kalemin büyüklüğünü sınırlar, ayrı kalem değildir. **K-005'te tam bu hata tipi gerekçe gösterilerek bir kalem sıfırlanmıştı.**

### 3d · Olgusal olarak yanlış — **TUTUYOR** `[EN SERT]`
Dosyanın **kendi D1 kalemi** Lindstedt'i aktarıyor: Yesrib'de güçlü Yahudi cemaatin varlığı **"tartışmasızdır"**, *"epigrafide ve edebiyatta iyi tanıklanıyor."* −0.50 kaleminin üç paralelliğinden **ikisi Yahudi/rabbinik kanaldan** ve o kanal için mekanizma **dosyanın kendi verisiyle belgeli.**

**Ve "sıfır" denen yerde bir aday var.** Firestone, *EQ* I: 192-193, "Azar": Kur'an'ın İbrahim'in babasına verdiği ad için üç türetme; **en çok kabul göreni** İbranice *Eliʿezer* (Yar. 15:2'de İbrahim'in **hizmetkârı**), baş hecesi Arapça *al-* sanılıp düşürülmüş. Spesifik bir metnin spesifik bir **yanlış okunması**.
Dosya bunu D10'da **ters yönde** kullanıyor: *"İbrahim'in babası Âzer (Terah değil) — kopyacı isim değiştirmez."* Firestone'un maddesi tersini söylüyor. **Kiel'den sonra ikinci ters-atıf.**
İki yönlü etki: (i) temas lehine — Yar. 15:2 ile temas gerektirir, "mekanizma yok" çöker; (ii) kova 4 aleyhine — metni önünde tutan biri hizmetkârı babaya çevirmez; bu **sözlü/bozulmuş** aktarımın imzası.

### Öneri: **+0.20 → 0.00, kalem silinir.** Meşru içeriği (kova 4 kurulamadı) 1. kalemin içine tam ağırlıkla yazıldı.
**Kapsam düzeltmesi:** +0.20'nin dayanağı D7 = Griffith, *JIQSA* 6/1 (2021): 137-166, başlık: *"The Narratives of 'the Companions of the Cave,' Moses and His Servant, and Dhū 'l-Qarnayn in Sūrat al-Kahf."* **Yalnızca sure 18 hakkında.** Üç paralelliğin hiçbiri kapsamda değil.

---

## 4 · TOPLAMA KURALI — asıl bulgu `[EN YÜKSEK ÖNCELİK]`

`L_küme = L_baskın + 0.3 · Σ(diğerleri)`, baskın = mutlak değeri en büyük kalem.

### 4a · Yapısal işaret kilidi
Baskın −0.50 iken diğer altı kalemin işareti çevirmesi için toplamlarının **> +1.667** olması gerekiyor. Bantların üst uçları toplamı **≈ +1.35**.
> **Diğer altı kalem, hepsi aynı anda bandının en uç noktasına çekilse bile kümenin işaretini çeviremez. Aritmetik olarak imkânsız.** Bastırılmıyorlar — **etkisiz kılınıyorlar.**

### 4b · Kural süreksiz; bildirilen kırılganlık bunun artefaktı
Baskın kalem el değiştirdiğinde küme değeri **sıçrıyor**: baskın kalem −0.50'den −0.40'a inince L −0.500'den −0.435'e atlıyor (0.10'luk değişim 0.065 sıçrama), çünkü "baskın" rolü `güçlü paralellikler`den `Dye`ya geçiyor. `max` seçimi kuralı **süreksiz** yapıyor.

| Toplama kuralı | `L_toplam` (küme uçta) | Karar |
|---|---|---|
| **Mevcut** (baskın + 0.3·Σ) | **+0.240** | **İŞARET DÖNER** |
| Ham toplam | +0.800 | döner |
| **İşarete duyarlı indirim** | **+0.030** | ancak mutlak uçta, kıl payı |
| √n etkin bağımsızlık | +0.022 | ancak mutlak uçta, kıl payı |

> **K-009'un "tek kırılganlık noktası" hükmü kuralın seçimine bağlıdır.**

### 4c · Kuralın kavramsal hatası
Korelasyon indirimi **aynı olguya bakan** kanıtların çift sayılmaması için var. Mevcut kural indirimi **işaretten ve korelasyondan bağımsız** uyguluyor. Sonuç: **kümenin işareti en büyük kalemin işaretine kilitleniyor** — altı kümenin hepsinde geçerli.

### 4d · Önerilen alternatif kural
```
neg = {L_j < 0},  poz = {L_j > 0}
g(G) = L_baskın(G) + ρ · Σ_{j∈G, j≠baskın} L_j     (G boşsa 0)
L_küme = g(neg) + g(poz)                            |L_küme| ≤ 2.0
```
İndirim **aynı yöne bakan** kanıtlar arasında uygulanır; karşıt yöndeki kanıt bastırılmaz. Kural süreklidir; ρ=1'de ham toplama, ρ=0'da "her yönden en güçlü kanıt"a indirgenir.

**İki zorunlu ek:**
1. **Kalibrasyon terimleri kalem değildir.** Bir kalemin derecesini/tavanını belirleyen bulgu o kalemin içine **tam ağırlıkla** yazılır; kalem olarak yazılıp %30'a bastırılması kalibrasyonun **sistematik olarak eksik uygulanması**dır.
2. **Kümeler-arası korelasyon kaydı.** Aynı olguyu iki kümede kullanan kalem çiftleri arşivde listelenmeli (bilinen: `01`/+0.20 ↔ `03/05/11`/Dye).

---

## 5 · "H1 lehine dört kalemden hangisi en çok hafife alınmış?"

**Cevap: +0.10 "Elenen paralellikler" — ama beklenen anlamda değil.**
Bu, kümedeki tek **taban oran** ölçümü: yöntemin kendi **yanlış-pozitif oranı**. 13 adaydan 4'ü düştü, **2'si fiilen Kur'an'dan sonraya çıktı** (PRE, Arapça Çocukluk İncili). Yöntemin kendi en iyi vakalarında ~%30 hata verdiği ölçülmüşse, bu **kanıt kalemi değil güvenilirlik çarpanıdır.** Şu an +0.10 yazılıp %30'a bastırılarak **+0.03**'e iniyor.

Aynı mantık +0.20'ye de uygulanıyor.
> **Kümenin dört "lehte" kaleminden ikisi aslında kanıt değil, baskın kalemin kalibrasyon terimi. Kümedeki asıl ölçüm hatası budur.**

Diğer ikisi: **+0.25 epigrafik sessizlik aşırı değerli** (EK zaten +0.10'a indirmişti); **+0.20 Sinai savunulabilir** ama EK'in +0.15'i daha doğru.

---

## 6 · ÖNCELİK SIRALI BULGU LİSTESİ

| # | Bulgu | Şiddet | Etki |
|---|---|---|---|
| 1 | Toplama kuralı süreksiz; "tek kırılganlık noktası" kuralın artefaktı | **KRİTİK** | K-009 yeniden yazılmalı |
| 2 | Baskın dışındaki altı kalem, hepsi uçta bile işareti çeviremez (gerekli +1.667, azami ≈+1.35) | **KRİTİK** | Kural değişikliği |
| 3 | `+0.20 "mekanizma yok"`: cehalet argümanı + çift sayım + yanlışlanamaz + olgusal olarak yanlış | **KRİTİK** | Kalem **silinir** |
| 4 | K-004 EK'in üç gerekçeli revizyonunu gerekçesiz geri aldı | **YÜKSEK** | ±0.105 |
| 5 | Âzar/Eliʿezer: Firestone D10'da tersine kullanılmış | **YÜKSEK** | D10 düzeltilmeli |
| 6 | Kiel'e Kur'an hakkında yön hükmü atfedilmiş; Kiel Kur'an'dan söz etmiyor | **YÜKSEK** | C1 yeniden yazılmalı |
| 7 | `01`/+0.20 Dye'ın H4'ünü zayıflatmıyor; zayıf rakibe puanlanmış | **YÜKSEK** | `01` gözden geçirilmeli |
| 8 | Mekanizma "gösterilmiş" değil "makul"; §5 B'den yüksek not yasaklıyor, A ile girilmiş | **YÜKSEK** | Derece A→B |
| 9 | Bereşit Rabba geç tanık; motif Jubilees/Apoc. Abraham'a kadar geri gidiyor | ORTA-YÜKSEK | Kova 4 → 3 |
| 10 | Kalibrasyon terimleri kalem yazılıp %30'a bastırılıyor | ORTA-YÜKSEK | Kural + tablo |
| 11 | Q 5:32 beyan edilmiş atıf; C2 savunma kırıcı, kabul edilen Mişna partikülarist | ORTA | Kalem içi |
| 12 | Griffith *JIQSA* 6/1 yalnızca sure 18; üç paralelliğin tavanı yapılamaz | ORTA | D7 daraltılmalı |
| 13 | IGT için P.Hamb.Graec. 1011 (4-5. yy) dosyaya girmemiş — **aleyhimize** | ORTA | Kalem içi (−0.10) |
| 14 | Dye kalemi hangi kovaya ait söylenmiyor; §5 provenansı kategorize edemiyor | ORTA | Protokol boşluğu |
| 15 | Dye'ın penceresi 6-18 yıl; Ṣanʿāʾ 1'in sure 19 kapsamı test edilebilir | ORTA | Yeni yanlışlama koşulu |
| 16 | Kod/El Kitabı "H1" etiketini ters kullanıyor | DÜŞÜK | Etiket |
| 17 | "Üç bağımsız paralellik" aslında iki kanal | DÜŞÜK | Metin notu |

**Tutmayan iki saldırı hattı (zorla hata icat edilmedi):**
- "Kathisma litürjisi Hicaz'a ulaştı mı?" — Dye böyle bir şey iddia etmiyor.
- "Dye ↔ van Putten çelişiyor mu?" — Hayır; 638 < 644, pencereler iç içe.

---

## 7 · ÖNERİLEN YENİ KATSAYI TABLOSU

| Kalem | Şu an | **Öneri** | Bant | Der. |
|---|---|---|---|---|
| Paralellik külliyatı — **kova 3** (taban oran ve tavan dahil) | −0.50 | **−0.30** | [−0.55, −0.10] | **B** |
| Dye: Q19 provenans (+ pencere itirazı; kova şeması dışı) | −0.30 | **−0.40** | [−0.65, −0.15] | B |
| Epigrafik sessizlik + tektanrıcılık | +0.25 | **+0.10** | [−0.05, +0.25] | A |
| Sinai karşı-hücumu | +0.20 | **+0.15** | [−0.10, +0.40] | B |
| Recasting | −0.10 | −0.10 | [−0.25, +0.05] | C |
| ~~Elenen paralellikler~~ | +0.10 | **kalem değil** | — | 1. kalemin kalibrasyonu |
| ~~Mekanizma/ortak hata yok~~ | +0.20 | **kalem değil** | — | 1. kalemin tavanı; §12/6 |

| | Mevcut kural | İşarete duyarlı kural |
|---|---|---|
| `L₀₃₋₀₅₋₁₁` | **−0.445** | −0.340 |
| `L_toplam` | **−0.895** | −0.790 |
| Başabaş önsel | **%88.7** | %86.0 |
| **Küme uca çekilirse** | **−0.035 → KORUNUR** | −0.140 → **KORUNUR** |

> **Konsolide tabloyla `03/05/11` artık tek kırılganlık noktası değil.** Kırılganlığın önemli kısmı, tek bir yargının dört kaleme bölünüp üçünün %30'a bastırılmasından doğuyordu.

---

## 8 · KÜNYE DENETİMİ

**Doğrulandı:** Berkes & Nocchi Macedo, *ZPE* 229 (2024): 68-74 · Tesei, "A Minimalist Answer", *RSO* 98/4 (2025) · Griffith, *JIQSA* 6/1 (2021): 137-166 (**yalnız sure 18**) · Sinai, "The Christian Elephant in the Meccan Room", *JIQSA* (2024) · van Putten, *BSOAS* (arketip 644-655) · Dye, "The Qurʾān and its Hypertextuality" · Firestone, "Azar", *EQ* I: 192-193 · Mişna Sanhedrin 4:5 vokalize metni · Kiel (TheTorah.com — Kur'an'dan söz etmiyor) · Birmingham Mingana 1572a içerik dökümü.

**`[DOĞRULANMADI]`:** ~~Klar 2020: 134, 137~~ **→ doğrusu Zahniser, böl. 4, ss. 134 ve 137** *(atıf K-037'de düzeltildi; bu satıra K-089'da işlendi — kırmızı takım çıktısı tarihsel kayıttır, satır silinmedi)* (D6'nın tek dayanağı) · C2'nin nüsha iddiası (Yeruşalmi + Geniza + Münih 95) · Urbach, *Tarbiz* 40 (1971) · Ṣanʿāʾ 1 alt metninin sure 19 kapsamı · Apocalypse of Abraham'ın kesin tarihi · EK'in kendi açık uçları (Villeneuve 227-228, Munt, Meyer, Powers).

---

## 9 · ÖNERİLEN İŞ SIRASI
1. **K-004'ü yeniden aç** — EK revizyonları onaylanacak mı? Bu kapanmadan küme sayısal olarak belirsiz.
2. **Toplama kuralını düzelt** (§4d); K-009'u kural duyarlılığıyla yeniden yaz. Altı kümenin hepsini etkiliyor.
3. **+0.20 kalemini sil**, eleme gerekçesiyle arşive yaz.
4. **D10 ve C1'i düzelt** (Firestone ve Kiel ters-atıfları) — künye disiplini önceliği.
5. **`01`'in +0.20'sini gözden geçir** — gerekçesi "radikal H4'ü eler" olarak daraltılmalı.
6. Ṣanʿāʾ 1 sure 19 taraması · Sinai excursus 1 · Klar ve C2 künye teyidi.
