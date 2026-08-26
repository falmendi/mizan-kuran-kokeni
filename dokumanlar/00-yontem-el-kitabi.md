---
title: "Yöntem El Kitabı — Kur'an Analizi (v1.0)"
proje: kuran-analizi
bolum: "00"
tur: yontem
durum: hazir
tags: [yontem, el-kitabi]
aliases: ["El Kitabı"]
frontmatter-karari: K-063
---

# Yöntem El Kitabı — Kur'an Analizi (v1.0)

Çekirdek Yönerge'nin işletim protokolüdür. Yönerge *ne yapılacağını*, bu el kitabı *nasıl yapılacağını* tanımlar. Çelişki hâlinde Çekirdek Yönerge geçerlidir.

---

## 1 · Hipotez uzayı ve her modelin riski

Bir model ancak **neyi beklemediğini** söylediğinde bilgi taşır. Aşağıdaki tablo her bölümde yeniden doldurulur.

| Kod | Model | Beklediği | **Beklemediği (risk)** |
|---|---|---|---|
| H1 | Tek-yazar bilinçli üretim | Tutarlı üslup, yazarın çıkarına hizmet eden içerik | Yazarın aleyhine ayetler; cevapsız bırakılan sorular |
| H2 | Sözlü sentez / çevre edinimi | Geç Antik motiflerin dolaylı, bozulmuş biçimde yansıması | Kaynak metinde olmayan yapısal yenilik |
| H3 | Doğrudan metinsel bağımlılık | Ayrıntı düzeyinde eşleşme, ortak hatalar, sözdizimsel iz | Kaynak metinlerin tam tersini söyleyen düzeltmeler |
| H4 | Kolektif üretim + geç redaksiyon | Katman izleri, üslup kırılmaları, geç dil unsurları | Erken el yazması tanıklığında yüksek metinsel istikrar |
| H5 | Deha + samimi öznel deneyim | Yüksek edebî güç, sahici tereddüt ve kriz izleri | Failin bilemeyeceği doğrulanabilir dış bilgi |
| H6 | Aşkın kaynak | Kaynağa özgü, dönemle açıklanamayan bilgi/yapı | Döneme özgü hata; sonradan yanlışlanan somut iddia |

**Kurallar**

- Modeller birbirini dışlamaz. Bileşik model (**H2+H5**, **H1+H3** vb.) kurulabilir ve çoğu bölümde kurulmalıdır.
- **H5 varsayılan rakiptir.** Bir bölüm H5'i açıkça ele almadan bitirilemez. "Sahtekâr yazar" varsayımı H5'in yerine geçmez.
- H6'nın "beklemediği" sütunu boş bırakılamaz. Boşsa bölüm eksiktir.
- Bir modelin lehine yorumlanan veri, aynı bölümde diğer beş model altında da değerlendirilir.

---

## 2 · Kanıt derecelendirme cetveli

| Not | Tanım | Örnek | Azami tekil ağırlık |
|---|---|---|---|
| **S** | Fiziksel/birincil: el yazması, radyokarbon raporu, kitabe, sikke, tarihi güvenli belge | Birmingham (Mingana 1572a) radyokarbon aralığı; Kubbetü's-Sahra kitabesi (72 h./691-92) | ±2.0 |
| **A** | Hakemli akademik uzlaşı veya eleştirel edisyonu bulunan erken kaynak | Déroche, Sadeghi–Goudarzi, Sinai, van Putten | ±1.0 |
| **B** | Canlı akademik tartışma; azınlık pozisyonu; tek uzmana dayanan tez | Luxenberg tezi; Wansbrough kronolojisi | ±0.5 |
| **C** | Zayıf: geç kaynak, tek tanık, eleştirel denetimi olmayan aktarım | 9. yy sonrası tek isnadlı rivayet | ±0.2 |
| **D** | Elenmiş: bağımsız desteği olmayan apolojetik/polemik, post-hoc yorum, döngüsel argüman | "19 kodu" türevleri; çeviriye dayalı kelime oyunu | **0.0 (nötr)** |

- **C ve D asla belirleyici olamaz.** D not alan malzeme metne girmez; 12 numaralı arşive eleme gerekçesiyle yazılır.
- Not, kaynağa değil **iddiaya** verilir. A derece bir kitapta geçen zayıf bir yan iddia C alabilir.
- Bir iddianın notu tartışmalıysa **düşük olan** geçerlidir.

## 3 · Kaynak politikası

**Birincil kabul edilenler:** el yazması yayınları ve dijital korpuslar, radyokarbon/kodikoloji raporları, epigrafi ve nümizmatik, modern-öncesi tefsir ve sözlükler (Taberî, Zemahşerî, Râzî, Lisânü'l-Arab, Kitâbü'l-Ayn), hakemli akademik literatür ve eleştirel edisyonlar.

**Etiketle kullanılabilenler:** `[apolojetik]` ve `[polemik]` kaynaklar. Bunlar **iddianın kaynağını göstermek için** alıntılanır, iddianın doğruluğunu desteklemek için değil. Ağırlıkları en fazla C'dir.

**Doğrulama kuralı:** Her atıf yazar + yıl + eser + sayfa/DOI taşır. Bir kaynağı web araması ile doğrulayamıyorsan metne koyma; `[DOĞRULANMADI]` listesine yaz. **Atıf, sayfa numarası veya alıntı uydurmak projeyi geçersiz kılar.** Şüphe hâlinde iddiayı düşür, atfı icat etme.

**Başlangıç literatürü** (kullanılmadan önce her biri tek tek doğrulanacak — bu liste bir hatırlatıcıdır, kaynakça değildir):

- *El yazmaları ve metin tarihi:* Déroche; Sadeghi & Bergmann; Sadeghi & Goudarzi; van Putten; Corpus Coranicum (BBAW); Nöldeke–Schwally *Geschichte des Qorāns*
- *Geç Antik bağlam:* Neuwirth; Reynolds; Griffith (*The Bible in Arabic*); Sinai
- *Şüpheci/revizyonist kanat:* Wansbrough; Crone & Cook; Shoemaker; Luxenberg `[tartışmalı]`
- *Aktarım ve isnad savunusu:* Motzki; Schoeler
- *Dış tanıklar:* *Doctrina Iacobi*; Hoyland, *Seeing Islam as Others Saw It*
- *Bilimsel iddia literatürü:* Bucaille `[apolojetik]`; Khalifa `[apolojetik]`; karşı-literatür `[polemik]`

Karşıt kanat (Wansbrough–Shoemaker) ile aktarım savunucusu kanat (Motzki–Schoeler) **her ikisi de** okunmadan aktarım bölümü yazılamaz.

---

## 4 · Ayet yorumlama protokolü (ön-kayıt) — Bölüm 09 ve 02

Bu projedeki en büyük hata kaynağı, bir ayetin anlamını modern bilgiye göre geriye dönük ayarlamaktır. Bunu engellemek için sıra **değiştirilemez**:

1. **Metin.** Arapça ibare, Uthmânî resm ve varsa kıraat farkları yazılır.
2. **Sözlük.** Anahtar terimlerin modern-öncesi sözlük tanıklığı verilir (en az iki bağımsız sözlük).
3. **Klasik tefsir.** En az üç modern-öncesi müfessirin anladığı anlam yazılır. **Anlam burada kilitlenir.**
4. **Kilit.** Kilitlenen anlam bölümde açıkça ilan edilir: *"Bu ayet şu anlama sabitlenmiştir: …"*
5. **Karşılaştırma.** Ancak bu adımdan sonra modern bilgiyle karşılaştırma yapılır.
6. **Dönem taraması.** "7. yüzyılda kimse bunu bilmiyordu" iddiası, aşağıdaki külliyatlarda **belgeli arama yapılmadan** kurulamaz: Yunan (Aristoteles, Galen, Hipokratik külliyat, Ptolemaios), Süryani (Hexaemeron literatürü, Narsai, Urfalı Yakub), Yahudi (Talmud, Midraş), İran (Bundahişn), Hint (Ayurveda, Aryabhata), İslam öncesi Arap şiiri ve halk bilgisi. Arama sonucu — bulunmuş olsun ya da olmasın — bölüme yazılır.

**Üç kova.** Her paralellik şu üçünden birine konur ve kova bölümde görünür:

- **Güçlü** — 4. adımdaki kilitli anlam modern bilgiyle örtüşüyor, dönem taramasında öncül bulunamadı, çeviriden bağımsız. → ±0.3'e kadar
- **Tartışmalı** — kilitli anlam kısmen örtüşüyor ya da dönem taramasında yakın öncül var. → en fazla ±0.1, **asla güçlü kanıt gibi sunulmaz**
- **Zayıf** — örtüşme ancak modern-sonrası okumayla kuruluyor, çeviriye bağlı, ya da öncülü belgelenmiş. → **0.0**, arşive gider

**Simetri kuralı:** Aynı protokol, dönem hatası iddiaları için de aynen işletilir. Metnin lehine olan örneği elerken kullandığın sertlik, aleyhine olan örneği elerken de kullanılır.

---

## 5 · Paralellik → bağımlılık protokolü — Bölüm 03, 05, 11

"Benzer" ile "alınmış" aynı şey değildir. Her paralellik dört seçenekten birine yerleştirilir:

1. **Ortak insanlık durumu / bağımsız oluşum** — motif evrensel (tufan, yaratılış, ahlak kuralları)
2. **Ortak çevre (paylaşılan Geç Antik havuz)** — kaynak metin gerekmeden dolaşımda
3. **Ortak üçüncü kaynak** — her iki metin de daha eski bir malzemeye bakıyor
4. **Doğrudan bağımlılık** — biri diğerinden alıyor

**4. şıkkı iddia etmek için üçü birden gerekir:**

- **Aktarım mekanizması:** Kim, hangi dilde, hangi tarihte, hangi coğrafyada? Mekanizması gösterilemeyen bağımlılık iddiası B'den yüksek not alamaz.
- **Ayırt edici ayrıntı:** Yalnız o kaynakta bulunan özgül unsur (özel isim, sayı, tuhaf ayrıntı, **ortak hata**). Ortak hata en güçlü delildir.
- **Yön testi:** Bağımlılık hangi yöne? Kaynağın tarihi, metnin tarihinden kesin olarak önce mi?

**Ters yön zorunluluğu:** Paralelliğin yanında **sapma** da raporlanır. Kaynak anlatının bilinçli olarak düzeltildiği, tersine çevrildiği veya reddedildiği yerler, saf bağımlılık modeline karşı veridir ve aynı ciddiyetle işlenir.

---

## 6 · Sayısal ve dilsel yapı protokolü — Bölüm 04

Sayısal iddialar "çatallanan yollar bahçesi" problemine en açık alandır: yeterince çok varyant denenirse tesadüfen çarpıcı bir sonuç **kesinlikle** çıkar.

**Zorunlu adımlar:**

1. **Ön-kayıt.** Test edilecek hipotez, sayım birimi (kelime? kök? harf? resm mi imlâ mı?), metin sürümü (Hafs? Warş?) ve besmelelerin sayılıp sayılmayacağı **veri görülmeden** yazılır.
2. **Tüm varyantlar raporlanır.** Denenip tutmayan her sayım biçimi yazılır. Sadece tutanı göstermek veri uydurmaktır.
3. **Serbestlik derecesi cezası.** Denenen makul varyant sayısı *k* ise, elde edilen p değeri kabaca *k* ile çarpılır (Bonferroni benzeri düzeltme) ve düzeltilmiş değer raporlanır.
4. **Boş model.** Aynı test, benzer uzunlukta bir kontrol külliyatına (klasik Arap şiiri, hadis derlemesi, İncil'in Arapça çevirisi) uygulanır. Kontrol külliyatında da çıkıyorsa iddia düşer.
5. **Metin sürümü hassasiyeti.** Sonuç imlâ/kıraat farkıyla bozuluyorsa iddia **D** notu alır.

Ön-kayıt yapılmamış hiçbir sayısal iddia bu projede kullanılamaz. Mevcut literatürdeki sayısal iddialar ancak yeniden — ön-kayıtla — test edilirse kullanılır.

Dilsel iddialar (üslup birliği, tür benzersizliği, *seci'* yapısı) için de aynı disiplin: karşılaştırma külliyatı olmadan "benzersiz" denmez.

---

## 7 · Biyografik kaynak protokolü — Bölüm 06, 07

Hz. Muhammed'in imkânlarına dair her cümle, **en erken tanığı ve tarih farkıyla** etiketlenir:

> Biçim: `[iddia] — en erken tanık: <eser, müellif ölüm tarihi>, olay ile arasındaki fark: <yıl>, isnad durumu: <…>`

- Kur'an metninin kendisi ile *sîre*/hadis külliyatı **ayrı veri kümeleridir**; karıştırılmaz.
- 8-9. yüzyıl kaynaklarına dayanan bir biyografik ayrıntı, kendi başına A notu alamaz.
- Karşı kanadın (geç derleme) ve savunucu kanadın (erken çekirdek) argümanları aynı bölümde verilir.
- **Okuryazarlık meselesi** hem lehte hem aleyhte kullanılan bir kozdur: *ümmî* teriminin modern-öncesi anlam yelpazesi 4. bölümdeki protokolle sabitlenmeden bu tartışmaya girilmez.
- **Dairesellik uyarısı:** Metnin olağanüstülüğünü failin imkânsızlığıyla, failin imkânsızlığını metnin olağanüstülüğüyle kanıtlamak döngüdür ve yasaktır.

---

## 8 · Bayes protokolü — Bölüm 08 ve 10

### 8.1 Tanım

Her veri kümesi *j* için:

$$L_j = \log_{10} \frac{P(E_j \mid H_6)}{P(E_j \mid H_{\text{en güçlü doğal}})}$$

Pozitif değer H6 lehine, negatif değer doğal model lehinedir. **Her `L_j` bir nokta tahmin değil, aralık olarak verilir:** `L_j = +0.30 [+0.10, +0.60]`.

### 8.2 Tavanlar

| Kural | Değer |
|---|---|
| Gerekçesiz tekil tavan | \|L_j\| ≤ **1.0** |
| Yazılı gerekçeyle tekil tavan | \|L_j\| ≤ **2.0** |
| Kanıt kümesi (cluster) tavanı | \|L_küme\| ≤ **2.0** |
| **Küresel tavan** | \|L_toplam\| ≤ **4.0** (bkz. 8.4) |

### 8.3 Korelasyon indirimi

Kanıtlar bağımsız değildir; dilsel yapı ile sayısal yapı, korunmuşluk ile aktarım aynı olguya bakar. Naif çarpma sahte kesinlik üretir.

Kümeler **sabittir**: `01 metin aktarımı`, `04 dil`, `04 sayısal`, `03/05/11 içerik paralelliği`, `06/07 biyografik`, `09 bilimsel temalar`. Yeni küme eklenemez.

Küme içi toplama:

$$L_{\text{küme}} = L_{\text{baskın}} + 0.3 \sum_{j \neq \text{baskın}} L_j \quad ,\quad |L_{\text{küme}}| \le 2.0$$

(*baskın* = mutlak değeri en büyük olan). Toplam: `L_toplam = Σ L_küme`.

### 8.4 Model yanlış-belirtim tabanı (ε) — küresel tavanın gerekçesi

Bütün çerçevenin yanlış olma olasılığı **ε** ile gösterilir: yanlış referans sınıfı, keşfedilmemiş bir el yazması, gözden kaçmış bir kaynak külliyatı. Bu durumda kanıt ayırt edici değildir (LR = 1). Yakalayıcı terimle düzeltilmiş Bayes faktörü:

$$BF_{\text{eff}} = \frac{1}{\dfrac{1-\varepsilon}{BF_{\text{ham}}} + \varepsilon} \;\;\xrightarrow[\;BF_{\text{ham}} \to \infty\;]{}\;\; \frac{1}{\varepsilon}$$

**Proje varsayılanı ε = 10⁻⁴ → \|L\| ≤ 4.0.** Bu, "bu tür öznel ve birbiriyle ilişkili bir kanıt kümesi 10.000:1'den güçlü bir oran taşıyamaz" demektir; çünkü çerçevenin tümden yanlış olma ihtimali zaten 10⁻⁴'ten büyüktür. ε her raporda açıkça yazılır ve okurun değiştirebilmesi için duyarlılık tablosu verilir (ε = 10⁻², 10⁻³, 10⁻⁴).

*Doğrulanmış davranış:* Küresel tavan olmadan altı kümenin tavana çekilmesi 10¹² gibi savunulamaz bir sonuç üretiyordu; ε tabanı bunu 10⁴'e indiriyor ve mütevazı değerlere hiç dokunmuyor.

### 8.5 Raporlama biçimi — nihai yüzde yok

Sonuç **üç sayı** ile raporlanır, tek bir olasılık ilanıyla değil:

1. **Bayes faktörü** `BF_eff`
2. **Başabaş önsel** `p* = 1 / (BF_eff + 1)` — *"önsel inancı p*'dan yüksek olan bir okur 50%'nin üzerine çıkar; düşük olan çıkmaz."*
3. **Sağlamlık kararı** (8.6)

Bu biçim, projenin "Tanrı'nın varlığını ölçmez" ilkesinin matematiksel karşılığıdır: önsel okura bırakılır, çalışma yalnızca **verinin önseli ne kadar oynattığını** raporlar.

### 8.6 Duyarlılık ve sağlamlık

- **Tornado:** Her küme tek tek çıkarılır; `log10 BF` değişimi büyükten küçüğe sıralanır. Tek bir kümenin işareti belirlediği sonuç "kırılgan" ilan edilir.
- **Düşmanca kalibrasyon:** Tartışmalı her `L_j`, bölümün eğilimine **en aleyhte** uç değerine çekilir ve model yeniden koşulur.
- **Karar:** İşaret düşmanca kalibrasyonda da korunuyorsa **sağlam**; değişiyorsa **sağlam değil** yazılır ve bölüm sonucu buna göre yumuşatılır.
- Hesap `bayes_protokol.py` ile yapılır; kod ve girdi tablosu 12 numaralı arşive konur. Elle hesap yapılmaz.

---

## 9 · Bölüm şablonu

```
# <NN> · <Başlık>

## 1. Soru
Tek cümlelik, yanlışlanabilir soru.

## 2. Veri
| # | Bulgu | Not (S/A/B/C/D) | Kaynak (yazar, yıl, sayfa/DOI) |

## 3. En güçlü karşı-model
Hangi model (H1–H6), en güçlü hâliyle, savunucusunun kabul edeceği ifadeyle.

## 4. Değerlendirme
Veri her iki model altında ne kadar beklenirdi? H6 bu bölümde neyi beklemezdi?

## 5. LR önerisi
L_j = ±0.00 [alt, üst] · küme: … · gerekçe: …

## 6. Yanlışlama koşulu
"Şu bulunursa bu bölümün sonucu düşer: …" (somut, aranabilir)

## 7. Açık uçlar
Bilinmeyenler, ulaşılamayan kaynaklar, [DOĞRULANMADI] listesi.

## 8. Kaynakça
```

## 10 · Kırmızı takım geçişi

Her bölüm, taslaktan sonra **bölümü yıkmakla görevli** bir okumadan geçer. Kırmızı takım şunları arar:

1. Kaynaksız veya doğrulanamayan cümle
2. Kilitlenmemiş ayet anlamı (4. bölüm ihlali)
3. Mekanizması gösterilmemiş bağımlılık iddiası (5. bölüm ihlali)
4. Ön-kayıtsız sayısal iddia (6. bölüm ihlali)
5. Karikatürleştirilmiş karşı-model
6. Tavan aşan veya gerekçesiz `L_j`
7. Motte-and-bailey kayması (iddianın güçlü ve zayıf hâli arasında gidip gelme)
8. Elenip arşive yazılmamış aleyhte veri

Bulgular bölüme işlenir; işlenmeyen bulgu 7. başlıkta "açık uç" olarak kalır. **Kırmızı takım geçişi yapılmamış bölüm yayına hazır sayılmaz.**

## 11 · Arşiv ve versiyon disiplini — Bölüm 12

- Elenen her iddia: iddia, kaynağı, eleme gerekçesi, eleme tarihi.
- Her `L_j` değişikliği: eski değer → yeni değer, gerekçe, tarih. Gerekçesiz katsayı değişikliği yapılamaz.
- `[DOĞRULANMADI]` listesi bölüm bölüm tutulur ve her turda yeniden denenir.
- Yöntem sürümü değişirse (v1.0 → v1.1) etkilenen bölümler yeniden koşulur; koşulmayanlar "eski sürümle üretildi" damgası taşır.

## 12 · Yasak listesi

1. Atıf, sayfa numarası veya alıntı uydurmak
2. Modern-öncesi tanıklığı olmayan ayet okumasını delil saymak
3. Çeviriye dayalı kelime oyunu kullanmak
4. Ön-kayıtsız sayısal iddia; başarısız varyantları gizlemek
5. Motte-and-bailey: iddianın güçlü ve zayıf versiyonları arasında kaymak
6. Karşı kanıt yokluğunu kanıt saymak (cehalet argümanı)
7. Karşı-modeli, savunucusunun tanımayacağı bir biçimde sunmak
8. Geç kaynağı erken tanık gibi kullanmak
9. Aleyhte veriyi arşive yazmadan elemek
10. Nihai bir yüzde/olasılık ilan etmek
11. Apolojetik veya polemik kaynağı etiketsiz kullanmak
12. Metnin olağanüstülüğü ile failin imkânsızlığını birbirine dayandırmak (döngü)
13. Tavanları aşan veya gerekçesi yazılmamış `L_j` girmek

---

## EK · İşleyen kurallar işaretçisi (2026-08-26 · 12c/K-061; sürüm v1.0 korunuyor)

Bu el kitabı v1.0'da kaldı; aşağıdaki kurallar sonradan karar kaydıyla eklendi ve **çelişki hâlinde karar kaydı + `08-ON`/`kalemler.py` esastır**:

- **Dört toplama kuralı birlikte raporlanır; ayrıcalıklı nokta tahmin yoktur** (K-013 + K-025). §8.3'teki kural dördünden biridir ("mevcut"). Tek sayı zorunluysa **"alt sınır"** yazılır.
- **Bant kuralı:** fiilen `08-ON` §1'in derece-türevli cetveli işler (S ±0.10/tavan 0.60 · A ±0.15/0.50 · B ±0.25/0.45 · C ±0.15/0.15 · D 0) — §2'deki azami-ağırlık cetveli değil. **K-061:** `KAYITLI` olmayan bantlar saf mekanik `L±h`; tavan yalnız katsayıyı sınırlar.
- **Baskınlık eşitliği (K-061):** birden çok kalem aynı en büyük |L|'yi taşıyorsa küme/grup değeri, eşit adayların her biri baskın sayılarak hesaplanan değerlerin **ortalamasıdır** (`bayes_protokol.grup_L` tek uygulamadır; betikler yerel kopya tutmaz).
- **`b*`** yalnız geçişi düzgün kurallardan raporlanır (K-022); **MC yayın değeri** dört kuralın en kötümseridir.

**v1.1'e geçiş** (bu kuralların gövdeye işlenmesi) §11 gereği etkilenen bölümlerin yeniden koşulmasını gerektirir — **karar Faik'te.**

---

*Sürüm 1.0 · Değişiklikler 12 numaralı arşive işlenir.*
