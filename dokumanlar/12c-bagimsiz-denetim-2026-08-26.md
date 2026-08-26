---
title: "12c · Bağımsız Denetim Raporu — 2026-08-26"
proje: kuran-analizi
bolum: "12"
tur: denetim
durum: hazir
tags: [denetim]
aliases: ["bağımsız denetim", "12c"]
frontmatter-karari: K-063
---

# 12c · Bağımsız Denetim Raporu — 2026-08-26

**Denetleyen:** Arşivden okuyan YENİ oturum (K-046/K-059'un öngördüğü denetim; önceki oturumlarla hiçbir teması olmadı — soru sorulması denendi, erişilebilir oturum yoktu; bulguların tamamı arşiv + betiklerden bağımsız üretildi).
**Kapsam:** Devir notunun zorunlu dört dosyası · `08-10-sentez` · `03-05-11` (+`03c`, `11e`) · `00-yontem-el-kitabi` · `01` · `06-07` · `09` · `04-sayisal-on-kayit` · `12b` · projedeki **8 Python betiğinin tamamı indirilip koşuldu** · yayınlanmış Sentez artifact'ının güncel içeriği okundu.
**Kapsam dışı:** korpusa bağlı 14 betik (korpus konteynerde yok — sayısal bloğun ham veri düzeyinde yeniden üretimi bu denetime girmedi); `temin/` PDF'leri (diskte); kaynakların birinci-el içerik doğrulaması (bu denetim **model ve arşiv tutarlılığı** denetimidir, kaynak denetimi değil).
**Senkron uyarısı:** Bu rapor yalnız **projeye** yazıldı. Devir notu kural 2 gereği Faik'in disk kopyasını (`analiz-arsivi/dokumanlar/`) kendisinin eklemesi gerekir — bu oturumun diske erişimi yok.

---

## 1 · YENİDEN ÜRETİM — **GEÇTİ**

`kalemler.py` + `bayes_protokol.py` + `sentez_hesap.py` indirildi, `python3 sentez_hesap.py` koşuldu. **K-047/K-060 durumunun bütün yayın sayıları birebir yeniden üretildi:**

| Test | Beklenen (arşiv) | Bulunan (bu oturum) | Sonuç |
|---|---|---|---|
| Dört kural `L` | −0.795 / −0.760 / −0.970 / −1.250 | aynı | ✓ |
| Başabaş önsel | %86,2 / %85,2 / %90,3 / %94,7 · **alt sınır %85,2** | aynı | ✓ |
| Monte Carlo (n=200k, tohum 7) | %1,00–2,20; yayın ≈%2,2 (mevcut, en kötümser) | 2,20 / 1,01 / 1,76 / 1,00 | ✓ |
| MC mevcut: ortanca · %5–95 | −0.866 · [−1.493, −0.153] · önsel [%58,7, %96,9] | aynı | ✓ |
| `b*` | 0.4120 (süreksiz, sıçrama 0.3346) / **0.3096 düzgün** / 0.2307 (süreksiz, 0.2103) / **0.2809 düzgün** → yayın ≈0.28 [0.28, 0.31] | aynı | ✓ |
| Küme-bazlı düşmanca `03/05/11` | +0.185 / +0.045 / +0.710 / +0.500 — **dört kuralda da çeviriyor; başka küme hiçbir kuralda çevirmiyor** | aynı | ✓ |
| ρ duyarlılığı | −0.600 … −1.250 (%79,9–%94,7) | aynı | ✓ |

Ayrıca: `kalemler.py` ↔ `08-ON` §2 tablosu **birebir aynı** (K-021 senkronu tutuyor) · `kural_karsilastirma.py`, `uzlastirma_03.py` (ESKİ sütunu donmuş tarihsel kaydı birebir üretiyor), `tani_i19.py`, `model_durumu.py` hepsi kanonik tabloyla tutarlı · `bayes_protokol_test.py` hatasız (suistimal senaryoları ε tavanında doğru kırpılıyor) · K-045/K-046/K-047 karar metinlerindeki ara tablolar betik çıktılarıyla uyumlu · **yayınlanmış Sentez artifact'ı K-047 durumunda** (alt sınır %85,2; nokta tahmin yok; ≈%2,2; b* %28–31; aralık −0,80…−1,25) — K-047'nin "rapor güncellendi" beyanı doğrulandı.

**K-020 sınıfı sürüm çatalı bulunamadı: kanonik zincir (`kalemler.py` → dört betik → `08-ON` §2/§4 → devir notu → yayınlanmış rapor) temiz.**

---

## 2 · YENİ BULGULAR (önem sırasıyla)

### D-01 · Kaynağa-göre kuralda eşitlik/sıra bağımlılığı — yayınlanan %90,3 ilan edilmemiş bir sıra kararına dayanıyor **[YÜKSEK — yöntem]**

K-047 Dye kalemini −0.20 → **−0.15**'e çekince, `Dye` kaynak grubunda **Dye (−0.15) ile Sinai (+0.15) mutlak değerce TAM EŞİT** oldu. Kural ("baskın = mutlak değeri en büyük olan") eşitlikte **tanımsız**; uygulama (`max(key=abs)`) sessizce **listede önce geleni** seçiyor — şu an Dye önce geldiği için grup değeri −0.105.

**Ölçüm:** `kalemler.py`'de iki satırın sırası değiştirilirse (içerik aynı):

| | Mevcut sıra | Ters sıra |
|---|---|---|
| Kaynağa-göre `L` | **−0.970** | **−0.760** |
| Kaynağa-göre önsel | **%90,3** | **%85,2** |
| Diğer üç kural · aralık · alt sınır | değişmez | değişmez |

Yani yayınlanan dört değerden biri, hiçbir yerde ilan edilmemiş bir sıra-kararına 0.21 log-birim duyarlı. K-022'nin "0.00 marjlar zararsız (iki kalem aynı değerde, hangisi seçilirse küme değeri aynı)" teşhisi **aynı işaretli** eşitlikler içindi (04 dil, 09); bu vaka **zıt işaretli** eşitlik, K-047'de doğdu ve teşhis o tarihten sonra yeniden koşulmadı. MC etkilenmiyor (sürekli çekilişte tam eşitlik olasılığı ~0); etki yalnız merkez-değer hesabında.

**Önerilen işlem:** Eşitlik kuralı **ilan edilip** karara bağlanmalı. Adaylar: (a) eşitlikte iki sıralamanın ortalaması (grup 0.00 → kaynağa-göre **−0.865 / %88,0**); (b) eşitlikte muhafazakâr uç (grup +0.105 → **−0.760 / %85,2**); (c) mevcut sıra bilinçli olarak benimsenir ve gerekçesiyle yazılır. Yayınlanan bir değeri değiştirdiği için **karar Faik'te**; karar verilene kadar %90,3'ün yanına eşitlik notu düşülmesi önerilir.

### D-02 · Bant-kural uyum taraması: İ-58 sınıfından 5 kalem daha + iki çelişen C-konvansiyonu **[ORTA — tutarlılık]**

K-045, İ-58'i yalnız Dye kalemi için bulmuştu; 34 kalemlik tam tarama hiç yapılmamış. Bu denetim yaptı (KAYITLI üçlü ve [0,0] bantlılar muaf). **Mekanik kurala (derece → yarım genişlik, saf `L±h`; K-028/K-047 emsali) uymayan kalemler:**

| Kalem | Der. | Fiilî bant | Mekanik | Fark |
|---|---|---|---|---|
| Imbert ters-etki | C | [−0.15, **+0.15**] | [−0.20, +0.10] | üst uç +0.05 geniş |
| Tür dönüşümü | C | [−0.15, **+0.15**] | [−0.25, +0.05] | üst uç +0.10 geniş |
| Recasting | C | [−0.15, **+0.15**] | [−0.25, +0.05] | üst uç +0.10 geniş |
| Paralellik külliyatı | B | [−0.55, **−0.10**] | [−0.55, −0.05] | üst uç 0.05 dar *(03c §7 önerisinden geliyor ama tabloda `KAYITLI` işareti yok)* |
| Âzar | A | [−0.25, **0.00**] | [−0.25, +0.05] | üst uç 0.05 dar |

Ayrıca **iki C-konvansiyonu birbiriyle çelişiyor:** K-028 kalemi [−0.20, +0.10] (alt uç tavana kırpılmamış) ↔ Stein [−0.05, +0.15] (üst uç tavana kırpılmış). Hangi tek konvansiyon seçilirse seçilsin ikisinden biri kural dışı kalıyor. Üç C kaleminin merkez yerine **sıfır etrafında simetrik** [−0.15,+0.15] taşıması ise iki konvansiyona da uymuyor.

**Ölçülen etki** (altısı saf mekanik banda çekilirse; merkezler sabit → toplamlar değişmez): MC `P(döner)` **2,20→1,83 / 1,01→0,59 / 1,76→1,40 / 1,00→0,52** (lehe); `b*` düzgün kurallar 0.3096→0.3161 · 0.2809→0.2841 (lehe, küçük); küme-düşmanca `03/05/11`: işarete-göre **+0.045→+0.080** (kırılganlık derinleşir), kaynağa +0.710→+0.605. **Hiçbir manşet değişmiyor**; ama bantlar tek bir ilan edilmiş kuraldan üretilmeli, muafiyetler (`03c`-kaynaklı paralellik bandı gibi) tabloda `KAYITLI` gibi işaretlenmeli. *(Not: mevcut uyumsuzluklar sonucu şişirmiyor — MC tarafında bugünkü bantlar yayın değerini mekanik banttan daha KÖTÜMSER gösteriyor.)*

### D-03 · "31 kalem" sayısı bayat — kanonik tabloda 34 kalem var **[DÜŞÜK-ORTA — doğruluk]**

Sayım: 01:5 · 04 dil:5 · 04 sayısal:1 · 03/05/11:**10** · 06/07:7 · 09:6 = **34** (9'u [0,0] bantlı; **oynayabilen 25**). "31" K-016 öncesi doğruydu; K-016 (+2) ve K-028 (+1) sonrası güncellenmedi. Geçtiği yerler: `08-ON` §4.4 ve §5 md. 2 ("31 kalemin hepsinde…"), `08-10-sentez` §2 ve §6.2, `sentez_hesap.py` §5 ve `model_durumu.py` çıktı metinleri, **yayınlanmış Sentez artifact'ı (2 yerde)**. Ayrıca `b*` yorum cümlesi gevşek: sıfır-bantlı 9 kalem hiç sapamaz; doğru ifade "**bandı sıfırdan geniş 25 kalemin** hepsinde, aynı yönde, bandın ~%28–31'i".

### D-04 · `03` A-tablosunda iki satır hâlâ "Kova 4" — sentezin "Kova 4 kurulamadı" hükmüyle yüzeyde çelişiyor **[ORTA — tutarlılık]**

A-tablosunda *İbrahim-putlar* ve *Mâide 32* satırları **Kova 4** taşıyor; oysa (i) tablonun kendi başlık kuralı Kova 4 için mekanizma DAHİL üç şartı birden istiyor ve iki satırın mekanizma hücresi "Makul" (gösterilmiş değil); (ii) `03c` §1b + `03` §F.4 "kova 4'ün mekanizma şartı gösterilmiş değil" diyor ve kalem **kova 3** olarak fiyatlanıyor; (iii) `08-10-sentez` H3 "**Kova 4 hiçbir paralellik için kurulamadı**" diyor. Katsayı doğru (külliyat kova-3 fiyatında); ama tasnif hücreleri K-015/K-016 sonrası güncellenmemiş ve sentez hükmüyle çelişir görünüyor. Şüpheci bir dış okur için bu, sentezin en güçlü cümlelerinden birini ("H3 büyük ölçüde elendi") zayıf gösterir. Hücreler düzeltilmeli ya da "K-016 öncesi tasnif" işareti almalı.

### D-05 · Tesei 2025 çelişkisi hâlâ canlı; K-048 çürütülmüş çerçeveyi tekrarladı **[ORTA — doğruluk]**

`11e` A3 açık hükümle kaydetti: **"D9 maddesi YANLIŞ ve silinmelidir"** — Tesei 2025 bir geri çekilme değil, **bağımlılık iddiasının savunusudur** ("minimalist" = kimlik sorusuna en tutumlu cevap). `12b` bunu B.4 #28'de kaydediyor. Ama `03` D9 hâlâ "**Tesei'nin geri çekilmesi**" diyor ve **K-048 (26 Ağustos) aynı çerçeveyi tekrarlıyor** ("Tesei 2025 geri çekilmesi D9'da duruyor"). İki arşiv dosyası zıt hüküm taşıyor; gövde metni hâlâ okunmadı. Katsayı etkisi yok (Zülkarneyn satırı kova 2-3, taban-oran kapsamı) ama K-014 sınıfı bir doğruluk işi: D9 ya `11e` doğrultusunda yeniden yazılmalı ya `[TARTIŞMALI — gövde okunmadı]` işareti almalı; Tesei 2025 gövdesi eşik listesinde kalmalı.

### D-06 · `08-ON` §4.1 tornado satırı bayat ve sıralaması güncel tabloda yanlış **[DÜŞÜK]**

Metin: "En etkilisi 03/05/11 (çıkarılırsa −0.450), sonra 09 (−0.425)". Güncel koşum: **09 çıkarılırsa −0.375 (en etkili)**, 06/07 → −0.430, 03/05/11 → −0.450. "−0.425" K-016 dönemi (toplam −0.845) kalıntısı. *(Tornado ≠ küme-düşmanca; kırılganlık hükmü etkilenmiyor — yalnız bu paragraf bayat.)*

### D-07 · Betiklerde etiket/metin kalıntıları **[DÜŞÜK]**

`model_durumu.py`'nin `sistematik()` ve `kume_bazli()` çıktıları hâlâ "**H1-ucu / H1-aleyhte**" diyor; çekilen uç **H6 ucu** (hesap doğru, etiket ters — `03c` bulgu #16'nın düzeltmesi `calistir()`'a uygulanmış, bu iki fonksiyona uygulanmamış). `sentez_hesap.py` §5 ve `model_durumu.py` "31 kalem" yazıyor (D-03).

### D-08 · `bayes_protokol_test.py` içinde gizli bir dışlama inceliği **[DÜŞÜK — yalnız test]**

Test dosyasındaki `cluster_L`, baskını `(ad, L)` çiftiyle dışlıyor; birebir aynı ada VE değere sahip iki kalem olsaydı ikisi birden düşerdi. Üretim kodu (`bayes_protokol.kume_L`) indeks tabanlı ve doğru; testin kendi verisinde tetiklenmiyor. Kayıt için.

---

## 3 · BAYATLIK / SENKRON BULGULARI (kanonik olmayan katman — tek konsolide liste)

Kanonik zincir temiz; aşağıdakilerin tamamı **türetilmiş/anlatı katmanında** ve K-020'nin dersi kapsamında ("elle güncellenen tablo çatallanır"):

1. **`08-10-sentez`:** §1 "Okunuşu" hâlâ **%86,6** ekseninde kurulu ve §4 "**−0.81**", §1 "**6.5:1**" diyor — K-025'in kaldırdığı ayrıcalıklı nokta tahmin, yorum paragraflarında yaşıyor (güncel karşılıklar: %85,2–%94,7 aralığı · −0.795 · kurala göre ~6:1–18:1; yayınlanmış artifact bunu **doğru** yapmış, kaynak markdown geride). §5 yanlışlama tablosu "Ṣanʿāʾ 1'in sure 19 kapsamı **henüz bakılmadı**" derken §6.7 aynı dosyada "kapandı — **var**" diyor (K-018) — iç çelişki. Başlık "rev. 2, K-018" bayat (içerik K-047'de). §6.5 "beş hata" sayımı çok bayat (karar kaydı K-020'den beri en az on düzeltme daha içeriyor).
2. **`06-07` §G "Güncel toplam":** üç kümelik ara-dönem tablosu (−0.695 · %83,2 · `03/05/11` = −0.50) hâlâ "Güncel" başlığıyla duruyor — **K-004 hatasını doğuran tablonun kendisi**; "tarihsel ara durum" işareti yok.
3. **`01`:** §E "Little… gövde metni doğrulanamadı" (K-050'de tam okundu, `01d` var) ve §F.9 "Dye'ın kendi metni" (K-047 + K-055'te okundu) bayat.
4. **`12b`:** Bölüm C'de İ-16 kapanışlarının çoğu işaretsiz (yalnız #1/#3/#7 "ÇÖZÜLDÜ"; #2, #4, #6, #8–18 sonradan çözüldüğü hâlde işaretsiz — İ-16 karar kaydında **18/18 kapandı**, 12b bunu göstermiyor); B.1 #9 (Little) ve B.17 #138 (Dye 2023) kapandı ama "AÇIK" duruyor; dolayısıyla başlık sayımları (**126 açık / 35 katsayıya bağlı**) en az 3–4 kalem bayat — `08-10-sentez` §6.6 bu bayat sayıları alıntılıyor. Yeni sayım yapılmadan bu iki rakam yayın metinlerinde kullanılmamalı.
5. **`08-ON`:** §2'de 09-satırı "K-005 — **ONAY BEKLİYOR**" ve §6 "Onay bekleyen kararlar" tablosu (K-004 K-012'de geri alındı; K-005/K-006 devirle uygulandı — aynı dosyanın başlığı bunu söylüyor); §7 iş sırası K-059/K-060'ın eşikli izlemesiyle çelişiyor; §4.1 (D-06).
6. **`09` §6:** "geçici" tablodaki embriyoloji bandı [−0.50, −0.15] — kanonik [−0.45, −0.15]; bölüm zaten GEÇİCİ etiketli, ama kanonik-üstünlük dipnotu yok.

**Öneri:** Bunlar tek bir senkron turunda, **disk ve proje birlikte** (devir notu kural 2) kapatılmalı; tek tek yamalamak yeni çatal üretir.

---

## 4 · GÖZLEMLER (karar gerektirmez; kayıt için)

1. **Sıfır-bantlı 9 kalem MC'ye hiç varyans taşımıyor.** "Argüman kalktı, veri eklenmedi → [0,0]" kalemleri için doğru tasarım; ama *Ümmî* (A; dosyanın kendi ifadesiyle "bağımsız ve karara bağlanamamış soru") ve *Peters* gibi "gerçek belirsizlik simetrik" kalemlerinde [0,0], gürültü katmanını hafifçe iyimser gösterebilir. Yön belirsiz ve küçük; sentezin sınırlar bölümüne bir cümle yeter.
2. **Yöntem El Kitabı v1.0 hiç sürümlenmedi.** §2'nin azami ağırlık cetveli (S ±2.0 · A ±1.0 · B ±0.5 · C ±0.2) ile `08-ON` §1'in fiilen yürüyen tavanları (0.60/0.50/0.45/0.15) iki farklı cetvel; dört-kural rejimi (K-013/K-025) ve bant kuralı el kitabında yok. El Kitabı §11'in kendi sürümleme kuralı kendisine uygulanmalı (v1.1) — pratik zaten doğru olanı yapıyor, belge geride.
3. **Korpusların sürüm/erişim tarihi hâlâ sabitlenmemiş** (12b'nin kendi açık kalemi — yineleniyor, çünkü sayısal bloğun S-derecesi buna dayanıyor).
4. MC'nin bağımsızlık varsayımı (iyimser) ile `b*`'ın tek-yön sistematiği (kötümser) çifti belgeli ve yeterli; ρ ve kural seçimi duyarlılık boyutu olarak doğru işletilmiş. **Metodolojik çerçevenin kendisine bu denetimde yeni bir itiraz bulunamadı.**

---

## 5 · HÜKÜM

1. **Sayısal durum yeniden üretilebilir ve kanonik zincir temiz.** K-020/K-021'in kurduğu tek-kaynak mimarisi işini yapıyor; bu denetim K-020'deki gibi bir sürüm çatalı **bulamadı**.
2. **İşaret dört kuralda da korunuyor ve bu denetimin pertürbasyonlarına dayandı:** mekanik bantlar (D-02) hiçbir işareti döndürmedi; eşitlik-sıra çevrimi (D-01) kaynağa-göre değeri −0.760'a çeker ama aralığı ve **alt sınır %85,2'yi** değiştirmez.
3. **"Tek kırılganlık noktası `03/05/11`" hükmü bağımsız olarak doğrulandı** — mekanik bantlarla işarete-göre düşmanca değeri +0.045→+0.080'e derinleşiyor; hüküm zayıflamıyor, güçleniyor.
4. **`KOŞULLU SAĞLAM` korunur** — iki şerhle: (a) D-01 karara bağlanana kadar kaynağa-göre sütununun (%90,3) yanında eşitlik notu taşınmalı; (b) "31 kalem" ifadeleri düzeltilmeden `b*` yorum cümlesi yayın metinlerinde kullanılmamalı.
5. Bulguların hiçbiri bir katsayının **değerine** itiraz değildir; tamamı kural-ilanı, tasnif tutarlılığı ve belge senkronu düzeyindedir. Kaynak-içerik denetimi (Galen *De Lacy* · Tbilisi A-144 · Q 18:86 varyantı — 12b'nin "en kritik üç açık" kalemi) bu denetimin kapsamı dışında ve hâlâ açıktır.

## 6 · ÖNERİLEN İŞLEM SIRASI

| # | İş | Sahip | Nitelik |
|---|---|---|---|
| 1 | **D-01** eşitlik kuralının ilanı ve seçimi (a/b/c) | **F** (hesap C) | Yayınlanan değere dokunur — yorum kararı |
| 2 | **D-02** bant konvansiyonunun tek kurala bağlanması + `KAYITLI` işaretleri + kalemler.py güncellemesi | C önerir, F onaylar | Mekanik + küçük yorum payı |
| 3 | **D-05** D9 düzeltmesi (`11e` A3 doğrultusunda) | C | K-014 sınıfı doğruluk işi |
| 4 | **D-04** A-tablosu kova hücreleri | C | Doğruluk/tutarlılık |
| 5 | **D-03/D-06/D-07** metin-betik düzeltmeleri ("31→34/25", tornado satırı, H1→H6 etiketleri) | C | Mekanik |
| 6 | **Bölüm 3** senkron turu — tek seferde, disk+proje birlikte; 12b sayımlarının yeniden türetilmesi | C | Mekanik |
| 7 | El Kitabı v1.1 (dört kural · bant kuralı · K-025) | C taslak, F onay | Belgeleme |

*Bu rapor hiçbir arşiv dosyasını değiştirmedi ve hiçbir katsayıya dokunmadı — denetleyen ile uygulayanın ayrı kalması için düzeltmeler uygulanmadı, önerildi. Karar kaydına işlenmesi (K-061 adayı) ve disk kopyası Faik'in/uygulayıcı oturumun tasarrufundadır.*

---

## EK · UYGULAMA KAYDI (aynı gün, mobil oturum — K-061)

Rapor tesliminden sonra Faik "burada devam edelim" dedi ve D-01/D-02 için **"Sen karar ver"** devri verdi (K-005 usulü). Kararlar ve tam sayı seti **`12-K061-esitlik-ve-bant-karari.md`**'de (masaüstü senkronunda ana karar kaydına taşınacak). Özet:

- **D-01 → ortalama kuralı** (`bayes_protokol.grup_L`; beş betiğin yerel `_g` kopyaları kaldırıldı). Kaynağa-göre: **−0.865 / %88,0**. Aralık ve alt sınır %85,2 değişmedi.
- **D-02 → saf mekanik `L±h`** (6 bant güncellendi; K-028/K-047 emsali). MC `P(döner)` **≈%1,8** (dört kuralda %0,52–1,83); `b*` düzgün kurallar **[0.28, 0.32]**.
- ⚠ **İkincil kırılganlık açığa çıktı:** `06/07`, yalnız kaynağa-göre kuralda düşmancada çeviriyor (+0.105) — iki kararın bileşkesi. **Bu raporun kendi D-02 etki ölçümü düşmanca tabloda yalnız `03/05/11` satırını raporlamıştı; `06/07` o koşumda tam 0.000 bıçak sırtındaydı ve görülmemişti** — denetimin eksik raporlaması olarak K-061'de kayıtlıdır (ders: bir düşmanca tablo raporlanırken bütün satırlarına bakılır).
- **İ-64 açıldı** (Faik'te): saf konvansiyonda C-derece kalemin stres testinde ±0.25 taşıyabilmesi ↔ bant kuralının "zayıf kalem büyük değer taşıyamaz" ruhu.
- `KOŞULLU SAĞLAM` korundu; hüküm "birincil `03/05/11` (dört kuralda) · ikincil `06/07` (yalnız kaynağa-göre)" olarak yeniden yazıldı.
- Güncellenen yerler: 8 betik · `08-ON` · `08-10-sentez` · `03-05-11` (D-04/D-05 dahil) · `DEVIR-NOTU` (rev. 17, senkron listesiyle) · yayınlanmış Sentez artifact'ı. **Bölüm 3'ün kalan senkron kalemleri ve K-061'in ana kayda taşınması masaüstü turuna bırakıldı** (gerekçe: kanonik karar kaydını mobilde elle yeniden yazma riski).
