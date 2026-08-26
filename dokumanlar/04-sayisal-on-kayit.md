# 04-A · SAYISAL YAPI DENEYİ — ÖN-KAYIT PROTOKOLÜ (v1.0, DONDURULDU)

> **Bu belge herhangi bir sonuç üretilmeden önce yazılmış ve dondurulmuştur.**
> Aşağıdaki kararlar sonuçlar görüldükten sonra değiştirilemez. Değiştirilirse, değişiklik
> gerekçesiyle birlikte 12 numaralı arşive yazılır ve sonuç "ön-kayıt ihlali" damgası taşır.
> Yöntem El Kitabı §6'nın uygulamasıdır.

---

## 1 · SORU

Kutsal metinlerde bulunan "sayısal mucize" örüntüleri, **tasarım** gerektiren bir olgu mu,
yoksa **büyük metinlerin kaçınılmaz istatistiksel artığı** mı?

Yanlışlanabilir biçim: *Bir metin, karşılaştırılabilir büyüklükteki başka metinlerin ve
kombinatoryal beklentinin ürettiğinden anlamlı biçimde daha fazla "çarpıcı sayısal örüntü"
üretiyor mu?*

## 2 · EMSAL

Yöntem yeni değil. Witztum–Rips–Rosenberg (*Statistical Science* 9/3, 1994) Tevrat'ta gizli
kodlar bildirdi; McKay–Bar-Natan–Bar-Hillel–Kalai (*Statistical Science* 14/2, 1999) aynı
prosedürü *Savaş ve Barış*'ın İbranice çevirisine uygulayarak eşdeğer "kodlar" buldu ve
iddiayı çürüttü. **Bu çalışma o yöntemi üç kutsal metne aynı çerçevede uygular.**
*(Bu iki künye deney sonrası doğrulanacak; şu an hafızadan yazılmıştır — `[DOĞRULANACAK]`)*

## 3 · KÜLLİYATLAR — dondurulmuş sürümler

| Metin | Sürüm | Kaynak | Birim |
|---|---|---|---|
| **Kur'an** | Hafs an-Âsım, harekeli | `risan/quran-json` (6236 ayet, 114 sure) | ayet |
| **İbranice Tanah** | Westminster Leningrad Codex | `openscriptures/morphhb` (39 kitap) | ayet |
| **Yunanca Yeni Ahit** | Nestle 1904 | `biblicalhumanities/Nestle1904` (morfolojili) | ayet |

**Sürüm hassasiyeti kuralı:** Sonuç, aynı metnin başka bir tanınmış sürümüyle (Kur'an: Warş;
Tanah: Halep; YA: SBLGNT/Textus Receptus) bozuluyorsa **D notu** alır ve elenir. Bu kontrol
ana deneyden sonra, en az bir aile için yapılacaktır.

## 4 · NORMALİZASYON — sonuçtan önce sabitlendi

- **Arapça:** harekeler ve tecvid işaretleri (U+064B–U+0652, U+0670, U+06D6–U+06ED) silinir;
  *tatwīl* silinir; elif varyantları (أ إ آ ٱ) → ا; ى → ي; ة korunur (ه'ye çevrilmez);
  besmele **her surenin başında sayılır**, ancak Tevbe'de yoktur ve Neml 27:30'daki iç
  besmele ayrı sayılır. Kelime = boşlukla ayrılmış dizi.
- **İbranice:** nikkud ve *teamim* (U+0591–U+05C7) silinir; *maqqef* (־) **kelime ayırıcı
  sayılır**; *ketiv* okuması esas alınır, *qere* yok sayılır; son harf biçimleri (ך ם ן ף ץ)
  normal biçimlere indirgenir.
- **Yunanca:** tüm aksanlar ve nefesler NFD ayrıştırmasıyla silinir; sonda sigma (ς) → σ;
  büyük/küçük harf ayrımı kaldırılır.
- Üç metinde de **noktalama, ayet numarası ve editoryal işaret sayıma girmez.**

## 5 · TEST AİLELERİ — dört aile, tamamı önceden tanımlı

**Kritik tasarım notu:** Kelime sırasını karıştırmak A, B ve C ailelerinde frekansları
**değiştirmez**, dolayısıyla bu aileler için doğru boş model karıştırma değil,
**kombinatoryal beklentidir**. Karıştırma yalnızca D ailesi için geçerli boş modeldir.

### Aile A — "Anlamlı sayı" isabetleri
Her metinde en sık geçen **ilk 500 kelime biçimi** alınır; kaç tanesinin frekansı önceden
belirlenmiş anlamlı sayılar kümesine düşüyor?
`S = {7, 12, 19, 40, 70, 99, 114, 144, 153, 313, 318, 365, 666, 786, 1000}`
**Beklenti:** frekans aralığı içindeki S elemanı sayısı ÷ aralık genişliği.
**Ölçüt:** gözlenen isabet ÷ beklenen isabet.

### Aile B — Eşit-frekanslı kelime çiftleri
İlk 500 biçim içinde frekansı **birebir eşit** olan kaç çift var? ("dünya/âhiret = 115/115"
tipi iddiaların ailesi.) **Beklenti:** frekans histogramından türetilir —
Σ over counts of C(n_k, 2), burada n_k = k frekansına sahip biçim sayısı.

### Aile C — 19'a (ve 7'ye) bölünebilirlik
Önceden tanımlı 12 toplulaştırma üzerinde: toplam ayet, toplam kelime, bölüm başına kelime
toplamları, bölüm numaraları toplamı, bölüm no + ayet sayısı toplamları, vb.
**Beklenti:** her biri için 1/19 (ve 1/7). Binom testi.

### Aile D — Eşit aralıklı harf dizileri (ELS / "Bible Code")
Metnin harf dizisinde, önceden belirlenmiş bir **kelime listesi** (her dilde 20 kelime,
sonuçtan önce sabitlenir) atlama aralığı d ∈ [2, 100] için aranır.
**Boş model:** aynı metnin **harf düzeyinde karıştırılmış** 100 kopyası (McKay yöntemi).
**Ölçüt:** gerçek metindeki isabet sayısının, karıştırılmış dağılımdaki yüzdelik konumu.

## 6 · KONTROL METİNLERİ
1. **Birbirlerine karşı:** üç kutsal metin birbirinin kontrolüdür.
2. **Karıştırılmış kopyalar:** D ailesi için, metin başına 100 permütasyon.
3. **Seküler kontrol:** temin edilebilirse karşılaştırılabilir uzunlukta Arapça
   gayri-kutsal metin. Temin edilemezse **bu eksiklik raporda açıkça yazılır.**

## 7 · ÇOKLU KARŞILAŞTIRMA DÜZELTMESİ
Toplam test sayısı k = (4 aile × 3 metin) + alt testler. Raporlanan her p değeri
**Bonferroni** ile düzeltilir ve **hem ham hem düzeltilmiş** değer verilir.

## 8 · BAŞARISIZLIK ve BAŞARI ÖLÇÜTLERİ — önceden ilan

Bir metnin **tasarlanmış sayısal yapı** taşıdığı ancak şu üçü birden sağlanırsa söylenir:
1. İlgili ailede gözlenen isabet oranı **kombinatoryal beklentiyi** aşacak;
2. Diğer iki kutsal metnin oranını, Bonferroni düzeltmesinden **sonra** anlamlı biçimde aşacak;
3. Sürüm değişikliğine (§3) **dayanacak**.

Üçü sağlanmazsa sonuç: *"bu ailede tasarım kanıtı yok"*.

**Simetri taahhüdü:** Bu ölçüt üç metne de aynen uygulanır. Kur'an lehine bir sonuç çıkarsa
aynı sertlikle sınanacak; aleyhine çıkarsa aynı biçimde raporlanacaktır.

## 9 · RAPORLAMA TAAHHÜDÜ
- **Denenen her varyant raporlanacak** — tutmayanlar dahil. Yalnız tutanı göstermek veri uydurmaktır.
- Kod ve ham çıktı 12 numaralı arşive konur.
- Elle hesap yapılmaz.

## 10 · ÖNGÖRÜ (deneyden önce kayda geçiyor)
Claude'un beklentisi: **üç metinde de A, B ve C ailelerinde kombinatoryal beklentiye yakın
sonuçlar; aralarında anlamlı fark yok.** B ailesinde ham sayının sezgiye aykırı biçimde
**yüksek** çıkması bekleniyor (eşit-frekans çiftleri kombinatoryal olarak yaygındır).
D ailesinde karıştırılmış kopyalarla ayırt edilemez sonuç bekleniyor.

*Bu öngörü yanlış çıkarsa aynen raporlanacaktır.*

---
**Dondurma zamanı:** külliyatlar indirildi, hiçbir sayım yapılmadı. İmza: bu oturum.
