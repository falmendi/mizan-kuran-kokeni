---
title: "08 / 10 · SENTEZ — Nihai Hesap ve Alternatif İnsanî Senaryolar"
proje: kuran-analizi
bolum: "08-10"
tur: sentez
durum: hazir
tags: [sentez, model]
aliases: ["sentez", "nihai hesap"]
frontmatter-karari: K-063
---

# 08 / 10 · SENTEZ — Nihai Hesap ve Alternatif İnsanî Senaryolar

**Tarih:** 2026-08-26 (rev. 3, **K-061**) · **Durum:** altı küme kapalı; 12c bağımsız denetimi yapıldı, D-01/D-02 kararları uygulandı
**Hesap:** `sentez_hesap.py` (kalem tablosu: `kalemler.py`, K-020; eşitlik kuralı: `bayes_protokol.grup_L`, K-061) · **Kalem tablosu:** `08-ON-model-durumu.md` + `03-05-11-icerik-paralelligi.md` §F

> **Etiket düzeltmesi (K-013 §0.2):** Bu projede **pozitif `L` = H6 (aşkın kaynak) lehine**, negatif `L` = doğal modeller lehine. Daha önceki bazı notlarda pozitif yön yanlışlıkla "H1 lehine" diye yazılmıştı; H1 zaten doğal modellerden biridir.

---

## 1 · NİHAİ HESAP

| Toplama kuralı | `L` | `BF_eff` | Başabaş önsel |
|---|---|---|---|
| Mevcut (baskın + 0.3·Σ) | **−0.810** | 0.155 | **%86.6** |
| İşarete göre ayrık | −0.775 | 0.168 | %85.6 |
| Kaynağa göre gruplu | −0.915 | 0.122 | %89.2 *(K-100)* |
| Ham toplam (indirim yok) | −1.300 | 0.050 | %95.2 |

> ### `L ∈ [−1.300, −0.775]` · başabaş önsel `∈ [%85.6, %95.2]` *(K-100 — Stein kalemi +0.10 → +0.05; K-047'den K-099'a `[−1.250, −0.760]` / `[%85.2, %94.7]` idi)*
> **İşaret dört kuralda da korunuyor.**

**Okunuşu:** Ayrıcalıklı nokta tahmin **yok** (K-025). Bu masaya önsel inancı **alt sınırın (%85,6) üzerinde** gelen bir okur, kural seçiminden bağımsız olarak altı kümenin verisinden sonra da %50'nin üstünde kalabilir; %95,2'nin üzerinde gelen okur dört kuralın dördünde de üstünde kalır. Kabaca, kurala göre **6:1 ile 20:1 arasında** doğal model lehine.

**Nihai yüzde ilan edilmiyor** (Sözleşme kural 6). Önsel okuyucunun; bizim işimiz oku ne kadar oynattığını göstermek.

### Küme katkıları (mevcut kural)

| Küme | `L` | Yön |
|---|---|---|
| 01 metin aktarımı | **+0.170** | H6 lehine |
| 04 dil | **+0.165** | H6 lehine |
| 04 sayısal | **0.000** | nötr (ön-kayıtlı null) |
| 03/05/11 içerik paralelliği | **−0.345** | doğal model lehine |
| 06/07 biyografik | **−0.380** | doğal model lehine |
| 09 bilimsel temalar | **−0.420** | doğal model lehine |

---

## 2 · SAĞLAMLIK — dört test

| Test | Sonuç |
|---|---|
| **Toplama kuralı** | Dört kuralın dördünde de işaret korunuyor: **%85,6 · %86,6 · %89,2 · %95,2** (sırasıyla işarete göre · mevcut · kaynağa göre · ham; K-100). **Ayrıcalıklı nokta tahmin yok** (K-025) |
| **Monte Carlo** (n=200.000, bantlar içinde bağımsız) | Ortanca −0.933; %5–95 aralığı [−1.606, −0.185]; başabaş önsel [%60,5, %97,6]; **P(işaret döner) ≈ %1,8** — dört kuralın en kötümseri; diğerleri %0,5–1,4 (K-022, K-047, K-061) |
| **Sistematik eğilim** | Bandı sıfırdan geniş **25 kalemin** hepsinde, aynı yönde, bandın bu kadarı sapmalı ki işaret dönsün (geçişi düzgün iki kural): **%30–32** (`b* ≈ 0.30`; K-100, K-061'de ≈0.28 idi). Mevcut ve kaynağa-göre kuralların eşikleri raporlanmaz — geçişleri süreksiz (K-022) |
| **Küme bazlı düşmanca** | **Birincil kırılganlık `03/05/11`** — dört kuralın dördünde de çeviriyor (+0.185 / +0.080 / +0.640 / +0.500; mevcut / işarete / kaynağa / ham). **İkincil: `06/07`, yalnız kaynağa-göre kuralda** (**+0.055**; K-061'de +0.105 idi, K-100'de yarıya indi). Diğer dört küme hiçbir kuralda çeviremiyor |

### Dürüst kayıt: marjın seyri
Önceki turda `b* ≈ 0.50` idi; `03/05/11` uzlaştırması güvenlik payını küçülttü. K-021/K-022: yayınlanan `0.34` hem ızgara artefaktıydı hem en iyimser kuraldan seçilmişti; mevcut kuralda eşikte L sıfırı geçmiyor, **atlıyor** — o kuralın eşiği raporlanmaz. **K-061 (12c denetimi):** kaynağa-göre kuralın değeri, K-047'nin yarattığı Dye/Sinai mutlak-değer eşitliğinde ilan edilmemiş liste sırasına bağlı çıktı; eşitlik kuralı (ortalama) ilan edildi, değer −0.970→**−0.865** (sonucu yumuşatan yönde). Mekanik bant taraması gürültü marjını **güçlendirdi** (en kötümser MC %2,2→%1,8) ama **ikincil bir kırılganlık noktası** açığa çıkardı (06/07, yalnız kaynağa-göre). **K-100 (Faik'in kararı, Stein +0.10 → +0.05):** MC en kötümser **%1,8 → %1,6**, ikincil kırılganlık **+0.105 → +0.055** (yarıya indi, kalkmadı), yayın `b*` ≈0.28 → **≈0.30**. **`KOŞULLU SAĞLAM` korundu.**

### Karar: **KOŞULLU SAĞLAM**
İşaret gürültüye ve kural seçimine karşı sağlam. **Birincil kırılganlık noktası `03/05/11`** — küme derinleştirildikten *sonra* da öyle kalıyor; sonuç bu kümenin katsayılarına dayanıyor. İkincil, kural-bağımlı nokta: `06/07` (yalnız kaynağa-göre kuralda).

---

## 3 · ASIL BULGU: MODELLER SIRALANDI

Tek bir sayı, çalışmanın en zayıf çıktısıdır. Asıl sonuç şu: **veri H6 ile "doğal" arasında karar vermiyor; doğal modellerin kendi aralarında karar veriyor.**

### H1 · Tek-yazar bilinçli üretim — **ZAYIFLADI**
*"Kur'an Muhammed tarafından uydurulmuştur"* iddiasının teknik adı budur.
- **Aleyhte pasajlar** (80:1-10, 66:1, 33:37): El Kitabı §1'e göre H1'in "beklemediği" sütununun tam içeriği. Bu pasajlar H5 karşısında atıl ama **H1'i doğrudan zorluyor**.
- **Hicaz okuryazarlık kısıtı** (Stein): H1 ve H3'ü zorluyor, H5'e dokunmuyor.
- **Patolojik alt-varyant elendi** (Aziz 2020).
- **Ama elenmedi:** bilinçli bir yazar aleyhte malzemeyi stratejik olarak da koyabilir.

### H2 · Sözlü sentez / Geç Antik çevreden edinim — **EN ÇOK DESTEKLENEN**
- Paralellikler **kova 2/3**'te (ortak muhit / ortak üçüncü kaynak), kova 4'te değil.
- **Dört taramada ortak hata bulunamadı** → metin-metin kopyalama değil; sözlü/dolaylı aktarımla uyumlu.
- Motifler Bereşit Rabba'dan yüzyıllar önce dolaşımda (Jubilees MÖ 2. yy, Pseudo-Philo MS 1-2. yy).
- **Yesrib Yahudi cemaati epigrafide ve edebiyatta belgeli** (Lindstedt).
- Dönem bilgisi Süryanice üzerinden erişilebilir (Sergius 536; Batlamyus; Galenos).
- 09: kilitli kozmoloji dönemin Yakın Doğu kozmografyasını paylaşıyor.
- **Yeni maddî kısıt (K-018):** Ṣanʿāʾ 1'in Uthmânî olmayan alt metni Sure 19:1–~74'ü taşıyor. Dye'ın modeli, Filistin'de 638 sonrası yazılan bir metnin ~6-12 yılda hem Uthmânî derlemeye hem Yemen'deki bağımsız bir sahabe kodeksine girmesini **ve** iki kolda bağımsız varyant birikmesini gerektiriyor.
- **Yeni temas göstergesi (K-018):** Âzar adının İbranice *Eliʿezer*'den türediği baskın akademik görüş (Fraenkel → Horovitz → Jeffery → Firestone → Netzer). Her iki rakip modelde de **Yahudi malzemesiyle temas** gerekiyor.
- **Kendi yanlışlayıcısı kısmen tetiklendi:** "kaynak metinde olmayan yapısal yenilik" — doğum+hurma füzyonu **yalnız Kur'an'da** (Dye'ın kendi ifadesi); Zülkarneyn'de demir+tunç yeniden işlemesi (Tesei); sistematik *recasting* (Zellentin, Witztum).

### H3 · Doğrudan metinsel bağımlılık — **BÜYÜK ÖLÇÜDE ELENDİ**
*"Kur'an Tevrat'tan ve İncil'den derlenmiştir"* iddiasının teknik adı budur. **Bu modeli en çok zayıflatan, kendi çalışmamızdır.**
- Dört taramada **ortak hata sıfır** — filolojik bağımlılığın altın standardı hiçbir dosyada gösterilmedi.
- **Kova 4 hiçbir paralellik için kurulamadı** — kova 4'ün üç şartından mekanizma şartı hiçbir satırda "gösterilmiş" değil, en iyi hâlde "makul" (`03` A tablosunun iki satırındaki eski "4" etiketi K-015/K-016 öncesinden kalmaydı; 12c D-04 ile düzeltildi).
- Tamer: pre-İslamî **Hıristiyan-Arap edebiyatı** ve **Arapça İncil çevirisi** *"genauso wenig belegt."*
- Gilliot'un kilit filolojik dayanağı (`mubīn` causative) Sinai/Stewart tarafından kesildi.
- Kathisma'nın ayırt edici ayrıntısı çöktü; sitedeki hurma kanıtı **8. yy Emevî** ve kazıcısına göre Kur'an etkisinin ürünü.
- Luxenberg reddedildi (de Blois: *"dilettantism"*); Lüling'in yöntemi döngüsel (kendi itirafı).
- Altı paralellik elendi (beşikte konuşma: en eski yazma 1299; karga/PRE: 8. yy ve İsmail'in eşlerini Ayşe/Fâtıma diye anıyor; Targum Şeni; yedi kat gök; Hâmân; Luxenberg).

### H4 · Kolektif üretim + geç redaksiyon — **RADİKAL BİÇİMİ ELENDİ, ILIMLI BİÇİMİ AYAKTA**
- **Elenen (Wansbrough tipi, 8. yy):** van Putten'in ortak imlâ argümanı + Sidky'nin dört ata kodeks stemması → **tek erken yazılı arketip, 24-34 h. / 644-655**. Radyokarbon. Imbert'in ~400 metinlik külliyatında **anlam düzeyinde varyant yok**.
- **Ayakta kalan (Dye tipi):** Q 19:1-63\*'ün 638 sonrası redakte edilmiş olması. **638 < 644** — Dye'ın penceresi van Putten'in arketip tarihinin *içinde*. Çelişki yok.
- **Kayıtlı kusur:** `01` kümesindeki +0.20'nin gerekçesi "H4'ü zayıflatır" idi; aslında yalnız **radikal** H4'ü zayıflatıyor. Gerekçe daraltılmalı (K-014 #7).

### H5 · Deha + samimi öznel deneyim — **ÇİZİLMEDİ**
- Aleyhte pasajlar ve samimiyet izleri bu modelle **uyumlu**.
- Sözlü kompozisyon kapasitesi **ampirik olarak belgeli**: Avdo Međedović 12.311 ve 13.326 dizelik icralar. "İnsan bunu üretemez" itirazı düşüyor.
- **Kendi yanlışlayıcısı test edildi ve tetiklenmedi:** H5'in "beklemediği" *"failin bilemeyeceği doğrulanabilir dış bilgi"*. Blok 09'da **Kova A boş çıktı** — sekiz "mucize" iddiasının hiçbiri altı adımlı anlam kilidinden geçemedi.
- **Varsayılan rakip ayakta duruyor.**

### H6 · Aşkın kaynak — **ELENMEDİ, AMA AYIRT EDİCİ ÖNGÖRÜSÜ BULUNAMADI**
- H6'nın "beklemediği": *"döneme özgü hata; sonradan yanlışlanan somut iddia."*
- Bloğun bulduğu en yakın şey: kilitli kozmoloji dönemin kozmografyasını paylaşıyor — 18:86'da İbn Abbâs ile Muâviye kıraat ihtilafını **Kaʿb el-Ahbâr'a Tevrat'ta ne yazdığını sorarak** çözüyor ("kara balçıkta batıyor"); 55:19-20'de Taberî'nin kendi tercihi berzah = **kara**; `falak` Kurtubî'de **Batlamyus'un dokuz feleği**.
- **Lehine:** 01 (radikal H4'ün elenmesi), 04 dil (Hicazî lehçe delili, arkaik Aramîce katman).
- **Nötr:** 04 sayısal — ön-kayıtlı test **iki yönde de** boş; ne yapı ne anomali.
- H6, iddia edildiği hâliyle bilimsel içerik gerektirmediği için Kova A'nın boş çıkması onu **çürütmüyor**; ama **ayırt edici** kılan da hiçbir şey bulunmadı.

---

## 4 · FAİK'İN İLK SORUSUNA CEVAP

Çalışma üç yaygın iddiayı incelemek için kurulmuştu. Teknik karşılıkları ve hükümler:

| İddia | Model | Hüküm |
|---|---|---|
| *"Kur'an Muhammed tarafından uydurulmuştur"* | **H1** | **Veri bu modeli zayıflatıyor** |
| *"Kur'an Tevrat'tan ve İncil'den derlenmiştir"* | **H3** | **Veri bu modeli büyük ölçüde eliyor** |
| *"Kur'an uydurmadır"* (genel) | H1 + H3 + radikal H4 | **Üçü de zayıflamış durumda** |

**Ayakta kalan doğal model bunların hiçbiri değil: `H2 + H5`** — Geç Antik çevreden sözlü edinim + olağanüstü kompozisyon kabiliyeti + samimi öznel dinî deneyim.

Bu ayrım kritiktir: `H2+H5` **aldatma içermez.** "Uydurma" iddiasının teknik biçimi H1'dir ve veri onu desteklemiyor. Yani **`L ∈ [−1.300, −0.775]` aralığı "Kur'an uydurmadır" demiyor**; "elimizdeki tarihsel veri, metni H2+H5 ile açıklamayı H6 ile açıklamaktan kurala göre yaklaşık 6 ilâ 20 kat daha az zorlar" diyor.

---

## 5 · BU SONUCU NE ÇÜRÜTÜR

| Bulgu | Etkisi |
|---|---|
| Bir paralellikte gerçek **ortak hata** (kaynaktaki bir yanlışın Kur'an'da yinelenmesi) | H3'ü diriltir, `03/05/11`'i −0.80'e iter |
| Q 19:1-63'ün **640 öncesine** tarihlenmiş bir yazmada bulunması | Dye'ın Q19 argümanını düşürür. *(Ṣanʿāʾ 1 alt metninin sure 19 kapsamına K-018'de bakıldı: **kapsıyor** [19:1-~74, folyo 22A-23B] — ama Sure 19 folyoları tarihlenmedi; koşul hâlâ açık ve test edilebilir)* |
| Klasik tefsirde, **modern bilgiyle örtüşen** ve dönemde karşılığı olmayan bir anlam kilidi | Kova A'yı doldurur, 09'u tersine çevirir |
| Sansürsüz özel epigrafide, vulgatadan **anlam düzeyinde** ayrılan, tekrarlanan bir okuma | H4'ü güçlendirir, `01`'i düşürür |
| Ön-kayıtlı sayısal testin kontrol korpusunda **çıkmayan** bir yapı | `04 sayısal`'ı 0.00'dan çıkarır |

---

## 6 · BU ÇALIŞMANIN SINIRLARI — dürüst liste

1. **Katsayılar duyarlılık parametresidir, ampirik frekans değildir.** Hiçbiri ölçülmüş bir olasılıktan türetilmedi.
2. **Kalemlerin 26'sının bandı post-hoc ilan edildi** (K-011; o dönemki 31 kalemden — bugün 34 kalem var, sonradan eklenenlerin bantları katsayıyla eşzamanlı ve mekanik kondu; K-061 bant konvansiyonunu tek kurala bağladı). Ön-kayıt disiplininin ihlali; tek hafifletici, bantların mekanik bir kuralla türetilmiş olması.
3. **Toplama kuralı keyfîdir.** Dördünü de koşturup aralık raporluyoruz, ama hiçbiri olasılık teorisinden türetilmiş değil (K-013). Eşitlik durumu da K-061'e kadar tanımsızdı.
4. **Kümeler-arası korelasyon modelde görünmüyor.** Korelasyon indirimi yalnız küme içinde çalışıyor; `01`/+0.20 ile `03/05/11`/Dye aynı olguya bakıyor ve bu hesaba girmiyor.
5. **Çalışma boyunca hatalar yapıldı, yakalandı ve düzeltildi** — güncel dökümü karar kaydındadır (K-003, K-007, K-012, K-014/015, K-020/021, K-023…K-060 içindeki düzeltme kayıtları ve 12c denetim bulguları). Bulunan hata sayısı, bulunmamış hata olmadığının kanıtı değildir; bu yüzden bağımsız denetim turları yapılıyor (son: 12c, 2026-08-26).
6. **Doğrulama derinliği sınırlı.** `12b`'nin 2026-08-25 sayımı: **142 `[DOĞRULANMADI]` kalemi, 126'sı açık, 35'i doğrudan bir katsayıya dayanıyor** — K-047/K-050 kapanışları ve 12c bulguları sonrası bu sayılar **yeniden türetilmeyi bekliyor** (masaüstü senkron turu); büyüklük sırası geçerli. Bu, sonucun işaretini değiştirmiyor ama kanıt tabanının **denetim derinliği** hakkında bir sınırdır.
7. **Doğrulanamayan kaynaklar** (K-018'de dördü kapandı): kalanlar — Persée/OpenEdition erişimi; Zahniser (eski "Klar") 2021: 134, 137 alıntı içeriği; Galenos'un *De Lacy* CMG V 3,1 cümlesi; Hilali 2017'nin folyo kapsamı; Cellard *JNES* 80/1. **Kapananlar:** Firestone *EQ* I:192-193 (okundu — **ters-atıf doğrulandı**), Gilliot'un resepsiyonu, Gobillot'nun resepsiyonu (**sıfır**), Ṣanʿāʾ 1'in sure 19 kapsamı (**var**).
8. ~~Kırmızı takım geçişi eksik~~ → **K-068'de yapıldı (2026-08-26):** 11-EK, 11b, 11c ve 13 geçti (küçük düzeltmelerle); dış-okur turu opsiyonel olarak açık.
9. **[0,0] bantlı 9 kalem Monte Carlo'ya varyans taşımıyor** (12c gözlemi) — "argüman kalktı" kalemleri için doğru tasarım; Ümmî/Peters gibi gerçek-belirsizlik-simetrik kalemlerde küçük bir iyimserlik payı olabilir.
10. **Bu çalışma Tanrı'nın varlığını ölçmez.** Belirli bir metnin tarihsel ve insanî açıklanabilirliğini tartışır. Metafizik soru veriyle kapanmıyor — **önselle** kapanıyor, ve önsel okuyucunun.

---

## 7 · NE ÖĞRENDİK — yöntem tarafı

Sonuçtan bağımsız olarak, bu çalışma altı yöntem aracı üretti:

1. **Anlam kilidi protokolü** — metin → modern-öncesi sözlük → ≥3 klasik müfessir → **kilit ilanı** → ancak sonra modern karşılaştırma → dönem taraması. Üç metne uygulandı; **Kova A üçünde de boş**, ama Tanah'ta dört kalem Kova A′'ya girdiği için **ayırt etme gücü kanıtlandı**.
2. **Ön-kayıt + kontrol korpusu** — sayısal blokta dört metne aynı test; %25.8 bozulmada bile p=0.747.
3. **"Yokluk ne zaman kanıttır?" ölçütü** — yalnız aranan şey iz bırakacak olsaydı. Sözlü aktarımın izsizliği kanıt değil; yazılı Arapça İncil çevirisinin yokluğu kanıt.
4. **"Dönemin okuru fark eder miydi?" testi ampirik olarak meşrulaştı** — Iulius Africanus MS ~220'de doğru astronomiyle kendi metnindeki tutulma yorumunu çürütüyor; müstensihler zor okumayı düzeltiyor.
5. **"Dönemin ortak yanlışı" kategorisi** — metin çevresinin *yanlış* inancını paylaşıyorsa bu insanî üretim lehine pozitif kanıttır (LR < 1), nötr değil.
6. **Kalibrasyon terimi ≠ kalem** — bir kalemin tavanını/derecesini belirleyen bulgu, ayrı kalem olarak yazılıp indirime uğratılamaz.
