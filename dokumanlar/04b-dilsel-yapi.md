---
title: "04-B · Dilsel Yapı"
proje: kuran-analizi
bolum: "04"
tur: envanter
durum: hazir
tags: [kume-04, dil]
frontmatter-karari: K-063
---

# 04-B · Dilsel Yapı
**Durum:** iki hatta tarama + kendi stilometrik ölçümümüz. Karar aşaması ortak.

---

## A · KENDİ ÖLÇÜMÜMÜZ — ve beklenmedik bir negatif sonuç

**Tasarım (sonuç görülmeden sabitlendi):** 2.500 jetonluk bloklar (Eder 2015 eşiği), birleşik Arapça korpusun en sık 150 jetonu, Burrows's Delta, korpus **içi** ortalama ikili uzaklık = üslup dağılımı. Düşük = homojen.

### İlk sonuç
| Korpus | Blok | Delta |
|---|---|---|
| Kur'an | 30 | **0,760** |
| Buhârî (çok râvi, aynı dil) | 222 | 1,043 |

Kur'an %27 daha homojen. **Boyut kontrolü:** Buhârî'den Kur'an büyüklüğünde 200 bitişik dilim → ortalama 1,093 (sd 0,008); Kur'an **z = −40**.

> ### ⚠ K-121 DÜZELTMESİ — bu sayının dörtte üçü bir ölçüm artefaktı
>
> Test, **künyeli korpuslarla yeniden koşuldu** (Kur'an: Tanzil.net Uthmânî/Simple, CC BY 3.0 · Buhârî: **LK-Hadith-Corpus**, Leeds + Kral Suud, Altammami vd. 2019, 97 bab, 7.345 hadis, 517.131 jeton). Betik **değiştirilmedi**.
>
> **Manşet üretildi:** Kur'an 0,764 · Buhârî 1,051 · %27 · **z = −46,8**. Yani kayıtsız korpusla hesaplanan sayı, künyeli korpusla da çıkıyor.
>
> **Ama yeni korpus isnâdı ayrı taşıyor, ve arşiv bu kontrolü hiç yapmamıştı.** Hadis metninin **%28'i isnâd zinciridir** ve Kur'an'da karşılığı yoktur. İsnâd çıkarılınca:
>
> | Karşılaştırma | Kur'an | Buhârî | Fark | Boyut kontrolü |
> |---|---|---|---|---|
> | tam hadis metni | 0,764 | 1,051 | %27 | z = −46,8 |
> | **yalnız matn** | **0,956** | **1,031** | **%7** | **z = −14,3** |
>
> **Mekanizma:** düşüş Buhârî'den değil **Kur'an'dan** geliyor (0,764 → 0,956). Özellik kümesi birleşik korpusun en sık 150 jetonu; tam metin kullanılınca bunların **33'ü Kur'an'da hiç geçmiyor** (`بن` · `حدثنا` · `حدثني` · `أخبرنا` ve râvi adları), 21'i binde 0,1'den seyrek. **54/150 özellik Kur'an için ölü**, ve her blokta sıfır olan bir özellik sıfır varyans üretip ortalama Delta'yı **mekanik olarak** aşağı çeker. İsnâd çıkarılınca ölü özellik 54 → 26.
>
> **Ölçüt sağlam:** aynı korpusun iki yarısı 1,046 / 1,053.
>
> **Yayınlanacak ifade:** *Kur'an, Buhârî'nin anlatı metniyle karşılaştırıldığında %7 daha homojen (z = −14,3).* Tam metinle %27 çıkar ama farkın büyük kısmı özellik kümesi kirlenmesidir.
>
> **Katsayı etkisi SIFIR:** `Stilometrik homojenlik (kendi ölçümümüz)` kalemi zaten `+0.00`, sıfır bantlı. Arşiv bu ölçümü hiçbir zaman kanıt saymamıştı — ihtiyat doğru çıktı. Kur'an içinde kısa/uzun ayet ayrımı da heterojenlik göstermiyor (0,790 / 0,771) — yani sonuç iki ayrı üslubun ortalanmasından doğmuyor.

### Ama kritik itiraz: kafiye kısıtı
Kur'an baştan sona secili, Buhârî nesir. Biçimsel kısıt tek başına üslup çeşitliliğini bastırabilir. Bunu test etmek için **biçimsel kısıtlı ama çok yazarlı** bir Arapça korpus gerekti: klasik Arap şiiri (`arbml/ashaar`, 254.630 şiir, şair ve dönem etiketli).

| # | Korpus | Yazar | Biçim | **Delta** |
|---|---|---|---|---|
| A | Kur'an | ? | secili | **0,846** |
| B | Buhârî | çok râvi | nesir | 1,079 |
| C | Klasik dönem, 6.000 şiir | **çok şair** | vezinli+kafiyeli | **0,946** |
| D | el-Buhtürî divanı | **tek şair** | vezinli+kafiyeli | **0,947** |

*(Hepsi 30 blok × 2.500 jeton, aynı 150 özellik, 60 tekrar.)*

### **BULGU: C ve D birebir aynı.**
**Tek yazarlı bir divan, çok yazarlı bir şiir derlemesinden daha homojen değil.** Yani bu yöntemin, bu ölçekte, **tek yazar ile çok yazarı ayırt edici gücü yok.**

Sonuç: Kur'an'ın düşük dağılımı (0,846) "tek yazar" olarak okunamaz. Biçim etkisi görünür (kafiyeli ~0,95 vs nesir 1,08) ama yazar sayısı görünmüyor. Kur'an bunların da altında — bunun nedeni yazar tekliği olabilir, register birliği olabilir, secî kısıtının şiirinkinden sıkı olması olabilir. **Ölçüm bunları ayıramaz.**

**Kapsam kaydı:** Bu bizim yöntemimizdir, Sadeghi'ninki değil. O, 7 kronolojik faz üzerinde morfem frekanslarının "eşzamanlı düzgünlüğü"nü kullanıyor. Bizim sonucumuz basit dağılım ölçümünün ayırt edici gücü olmadığını gösterir; **Sadeghi'nin daha ayrıntılı tasarımının gücü olup olmadığı ayrı bir sorudur** ve burada test edilmemiştir.

---

## B · LİTERATÜR: STİLOMETRİ

| Kaynak | Bulgu |
|---|---|
| **Sadeghi**, *Arabica* 58 (2011): 210-299 | Yayıncı özetinin kendi cümlesi: *"It also shows that the Qurān has one author."* 4 bağımsız gösterge (ortalama ayet uzunluğu; en sık 28 morfem; 114 yaygın morfem; 3.693 seyrek morfem) 7 faz boyunca **düzgün** değişiyor. Sıralama Nöldeke değil, **Bazargan'ın 22 fazlısından** türetilmiş |
| **Stefanidis**, *ReOrient* 9/1 (2024): 70-95 | *"Stylometry cannot produce a chronological order; it can only put one to the test."* Birim tanımı sonucu belirliyor; korpus kısa; paralel korpus yok |
| **Sidky** (2019, **yayımlanmamış**) | Erken Mekkî sureler "üslupsal olarak ayrık", çok yazarlılığa işaret **edebilir**; ama korpus kısalığı kesinliği engelliyor → **kararsız** |
| **Sayoud** (2014-2025) | 14 Kur'an segmenti tek küme; Kur'an ve Buhârî ayrı kümeler. **Ama:** segmentleri ~2.076 kelime, Eder'in 2.500 eşiğinin altında (kendisi kabul ediyor) ve Kur'an–Hadis farkı **tür farkı** olabilir |
| **Bannister** (2014) | 3-tabanlı tekrar %52,18; Medenî sureler Mekkî'den belirgin daha formülcü |
| **Klar, Marianna, Review Article: "An Oral-Formulaic Study of the Qurʾan. By Andrew G. Bannister. Lanham: Lexington Books, 2014," *Journal of Qurʾanic Studies* 19/1 (2017): 97-131**, DOI `10.3366/jqs.2017.0269` — burada s. 102-121. **(K-038: künye tamamlandı. K-026'da "doğrulanamadı, muhtemelen yanlış" demiştim — YANLIŞTI. `JQS` 19/1'de Klar'ın İKİ ayrı yazısı var: sure-yapısı makalesi s. 1-40 ve bu değerlendirme makalesi s. 97-131. Bizim 102-121'imiz ikincisinin içinde bir aralık; eksik olan yalnız BAŞLIKTI.)** | Bannister'a: "base" tanımı istatistiksel tesadüfü formül sayıyor; **kontrol korpusu yok**; hapax mantığı Lord'la çelişiyor |
| **Eder**, *DSH* 30/2 (2015) | Güvenilir yazar atfı için asgari 2.500-5.000 kelime, **yöntemden bağımsız** |

**Sadeghi'nin mantıksal boşluğu (Sidky'nin itirazı):** eşzamanlı düzgünlük tek yazarlılığın **yeterli** kanıtı değil — koordineli bir redaksiyon geleneği de düzgünlük üretebilir. **Bizim C/D ölçümümüz bu itirazı bağımsız olarak destekliyor.**

Ayrıca: Sadeghi'nin analiz birimi Bazargan'ın **sure-altı blokları**. Bu, örtük olarak "sureler bileşiktir" tezini kabul ediyor; itirazı blokların farklı **ellerden** çıktığına.

---

## C · TÜR: "benzersizlik" iddiası karşılaştırmaya dayanmıyor

- **Stewart**, *JQS* 24/1 (2022): 1-45 — sonuç cümlesi: **"the Qur'an not only draws on pre-existing genres but also modifies and transforms them."** ⚠ **BU METİN HÂLÂ OKUNMADI (K-099) — AMA KALEM ARTIK BUNA BAĞLI DEĞİL (K-105).** Faik'in yüklediği dosya Stewart'ın **başka** bir makalesiydi (aşağıya bkz.); alıntı orada **bulunamadı**. Alıntının kendisi şüpheli değil — *JQS* 24/1'in ScienceOpen'daki özü *"Kur'an'ın hem mevcut metinsel türleri benimsediğini hem de dönüştürdüğünü"* diyor, yani aynı içerik — ama **birebir cümle birincil metinden görülmedi.** `[DOĞRULANMADI — metin]` **Künye borcu olarak durur; kalem K-105'te aynı yazarın başka bir metninden birinci elden kuruldu.** Saydığı türler: ceza kıssaları, *mathal*, *duʿāʾ*, kehânet yeminleri, *mā adrāka* yapıları, tılsımlar, hitabetler, beddualar, hikmet edebiyatı, anlatı, litürji. Kur'anî türleri tanımak **İslam öncesi kâhin geleneğini** bilmeye dayanıyor.
- **Flowers, Adam, "Reconsidering Qurʾanic Genre", *JQS* 20.2 (2018): 19-46**, DOI `10.3366/jqs.2018.0336` — Kur'an tek tür değil; Âl-i İmrân tek başına **34 ayrı sözce ve dokuz edebî tür** içeriyor. **✅ BİRİNCİ ELDEN OKUNDU (K-098).** Çekirdek dayandı, ama dört nokta düzeltildi ya da eklendi:

  1. **Sayı doğru, ama Flowers'ın kendisi kadar sert değil.** Sonuç bölümü (s. 42) açıkça şunu diyor: *"sözcelerin bazılarının tam sınırları tartışılabilir."* Yapısal dökümde en az altı bölünme **kendi eliyle şüpheli** işaretli: *"v. 116-117 ek bir sözce olabilir"* · *"ya v. 70 ya v. 71 bir ekleme, ya da birbirinin varyantı"* · *"belki iki sözce"* · *"v. 95 önceki sözcenin sonuna ait olabilir"* · *"sonraki sözceye bağlanabilir"* · v. 200 *"(ekleme)"*. **34, kesin bir sayım değil, gerekçeli bir bölümlemedir.**
  2. **Dokuz tür DÜZ DEĞİL, ÜÇ KATMANLI.** Dört **birincil** (creed · dinî-siyasî yorum · peygamber anlatısı · nasihat) + dört **ikincil** (monografi · anlatı tefsiri · proem · epilog) + bir **üçüncül** (risale = surenin kendisi). Arşivin "dokuz edebî tür" ifadesi bu hiyerarşiyi düzleştiriyordu.
  3. **Makale bir SONUÇ değil, bir YÖNTEM ÖNERİSİ.** Kendi ifadesiyle (s. 19): *"Bu makale, Kur'ânî türe yaklaşmak için edebî bir çerçeve formüle etme yolunda **ilk bir deneme** niteliğindedir."* Âl-i İmrân analizi de *"çerçevenin etkinliği için bir **vaka çalışması**"* (s. 32). Tek sureye uygulanmış bir ilk deneme.
  4. **⚠ FLOWERS'IN KENDİ DİPNOTU BU KALEMİN YÖNÜNE KARŞI ÇALIŞIYOR.** Dipnot 45: *"Kur'ânî derlemenin çok katmanlı olduğu yolundaki bu argüman, Kur'ânî türün üç düzeyinden hiçbirinin edebî ya da teolojik önemini **zayıflatmayı hiçbir biçimde amaçlamamaktadır**. Aksine, Kur'an külliyatının daha küçük türsel biçimlere ayrılması, **Kur'an'ın karmaşık edebî başarısının daha iyi takdir edilmesini** sağlar."* Ayrıca s. 43: *"Derlemeyi kimin denetlediği, ne zaman ve neden derlendiği belirsizdir, ve surelerin ve/veya Kur'an külliyatının edebî üretimi ile düzenlenmesinde **Peygamber'in payı dışlanamaz**."* Arşiv bu kaynağı *"benzersizlik iddiası zayıflıyor"* hattında kullanıyordu; **yazar tam bu çıkarıma karşı önceden şerh düşmüş.**
- **Stewart, Devin J., "Speech Genres and Interpretation of the Qurʾan", *Religions* 12/7 (2021): 529**, DOI `10.3390/rel12070529`, açık erişim CC BY — **✅ BİRİNCİ ELDEN OKUNDU (K-099), ama bu ARŞİVİN ANDIĞI MAKALE DEĞİL.** Aynı yazarın komşu bir çalışması. Kalemi kapatmaz; kayda geçirilme sebebi üç bulgu:
  1. **Arşivin tür listesinin kaynağı büyük ölçüde burada.** Stewart s. 11'de kendi incelediği türleri sayıyor: *"kehanet yeminleri, alâmetler, koruyucu tılsımlar, ilahî sıfatlar, dua, hitabeler ve kökteş beddua."* Arşivin `04b`'deki listesiyle yedi kalem örtüşüyor.
  2. **Türlerin İslam öncesi kâhin repertuvarına bağlanması doğrulandı** ve birincil tanıkla: kehanet yemini türü *"İslam öncesi kâhinlerin repertuvarının bir parçası"* olarak **İbn Hişâm'ın *Sîre*'sinde** tanınıyor (s. 12); *mā adrāka* yapısı için de aynısı (s. 14). Kalemin yönünü destekler.
  3. **⚠ AMA STEWART'IN KENDİ İHTİYAT KAYDI KALEMİN GÜCÜNÜ SINIRLIYOR.** Sonuç, s. 28: *"İslam öncesi kâhinlerin sözlü icraları söz konusu olduğunda, **İslamî gelenek sınırlı malzeme muhafaza eder** ve Yunanistan ile eski Yakın Doğu'nunkiler gibi başka kehanet geleneklerine başvurmak, İslamî kaynakların sağladığı bilgideki boşlukları doldurmakta yararlı olabilir."* Yani *"önceden var olan türler"*in Arabistan'daki karşılaştırma tabanı **ince**, ve boşluklar dışarıdan dolduruluyor. Arşiv bunu taşımıyordu.
  4. **Yan bulgu, `01`/`04` kronoloji hattına dokunuyor** (yeni kalem açılmadı, not): Stewart s. 9'da, Kur'ânî biçim incelemelerinin *"baştan Mekkî'den Medenî'ye zamanla değiştiklerini gösterecek biçimde kurulması"* tehlikesini kaydediyor. Flowers'ın (K-098) Nöldeke sıralamasının aslında bir **tür** sıralaması olabileceği tezini bağımsız olarak destekler yönde.
  5. **Yan bulgu, `03`/`06-07` hattına dokunuyor** (not): Stewart *esbâbü'n-nüzûl*'ün bir kısmını kısmen **iade ediyor** — bazı rivayetler *"esasen form-eleştirel bir işlem"* yapıyor ve *"bir Kur'an pasajının ait olduğu özgül türü doğru biçimde teşhis edebiliyor"*; hatta rivayet tarihsel olarak doğru olmasa bile *"yorumsal içgörü geçerli kalır"* (ss. 22-23). Bu bir **tarihsellik** iddiası değil, bir **yorum değeri** iddiasıdır; öyle kaydedildi.
- **Stewart, Devin J., "Introductory Oaths and the Question of Composite Surahs", in Klar (ed.), *Structural Dividers in the Qurʾan*, Routledge 2021: 267-337** (70 s.) — **✅ BAŞTAN SONA BİRİNCİ ELDEN OKUNDU (K-105).** Aranan *JQS* 24/1 (2022) temin edilemeyince alternatif arandı ve **zaten `temin/`de duran Klar cildinin 8. bölümü** çıktı. **Kalemin çekirdeğini Stewart'ın kendi cümlesiyle veriyor (s. 285):**
  > *"Kur'an'ın bu tür giriş yeminlerini kullanması, **açıkça**, Arabistan'ın İslam öncesi kâhinleri ya da pagan din uzmanları olan ***kuhhān* tarafından icra edilen belirli bir kehanet konuşması türünden alır.**"*

  **Dönüşüm ayağı**, Stewart'ın onaylayarak aktardığı Bell cümlesinde (s. 274): *"Muhammed kâhin sayılmaya itiraz etti (Q 52:29, 69:42) ve **söylemlerinin biçimi ve içeriği geliştikçe bu itiraz haklı çıktı**; ama başlangıçta konumu bir kāhin'inkine… benzerdi."* Yani kâhin biçiminden başlayıp ondan uzaklaşarak gelişiyor.

  > ### ⚠ **AMA İKİ İHTİYAT KAYDI VAR, VE BİRİNCİSİ ARŞİVİN KENDİ YÖN TESTİDİR.**
  > **(a) Döngüsellik — Stewart'ın kendi beyanı (ss. 285-286, 288):** *"…İslamî literatürde kaydedilen bu tür metinlerin bir kısmının Kur'an'dan etkilenmiş olması muhtemeldir, **öyle ki döngüsel akıl yürütme riski vardır**"*; ve daha sert: *"bu kehanet beyanları İslam öncesi kehanetlerin örnekleri olarak anlaşılamaz, **daha ziyade esasen Kur'ânî metinlerin taklidine dayanmak zorundadır**."* **Yapı, `11e`/F.3'teki Kathisma vakasının aynısı:** orada da tek maddî kanıt (Mozaik 54) **Kur'an'ın etkisinin ürünü** çıkmış ve yön testi ters işlemişti. Stewart'ın savunması olasılıkçıdır (*"yeterince çok metin toplanırsa olasılık güçlenir"*), belirsizliği kaldırmaz.
  > **(b) Adı konmuş muhalif (s. 274):** *"**Blachère**… Nöldeke ve Bell'in aksine, **İslam öncesi kâhinlerin sözleriyle çok az ortak yanları olduğu** görüşünü dile getirir."* Arşiv hattı tek sesli aktarıyordu.
  >
  > **Katsayı oynatılmadı.** Stewart'ın çekirdek iddiası kalemi **destekliyor**; döngüsellik bir kanıt-tabanı ihtiyatıdır, yön çevirmez. Bu iki kayıt artık kalemin neden **küçük ve C derece** olduğunu birincil kaynaktan gerekçelendiriyor.
  >
  > **Yan bulgu (hat açılmadı, çifte sayım yok):** bölümün asıl sonucu `01`/`03` alanına düşüyor — sekiz test suresinden **üçü bileşik, beşi değil**; Stewart bunu *"ara bir konum"* diye niteliyor: *"Kur'an'ın sureleri ne baştan sona tek parça, ne de yamalı bohça."* Somut editöryel izler gösteriyor (Q 56:75 ve 69:38'de *fa-*, Q 74:32'de *kallā*, Q 74:42'de kafiyeyi bozma pahasına *al-jaḥīm* → *saqar*). Not olarak kayıtta.
- **Neuwirth** (1981) — erken Mekkî surelerde **80 farklı kafiye biçimi**, geç dönemde 8'e düşüyor: bilinçli edebî çeşitlilik.
- **Friedman**, *Der Islam* 87 (2012): 130-156 — Neuwirth'in yapısal bölümlemesi "açık biçimsel sınırlar yokluğunda zorunlu olarak öznel".

**Değerlendirme:** "Kur'an türsel olarak benzersizdir" iddiası, karşılaştırma yapıldığında **dönüşüm** iddiasına indirgeniyor — ki bu farklı ve çok daha savunulabilir bir iddia, ama i'câz argümanını taşımıyor.

---

## D · İ'CÂZ DOKTRİNİNİN TARİHİ — ümmî'nin aynısı

- Kur'an'da *i'câz/mu'ciza* "taklit edilemezlik" anlamında **geçmez**; kelime *âyet*'tir.
- Terimin başlıkta ilk kullanımı: **el-Vâsıtî** (ö. 306/918), eser **mevcut değil**. Günümüze ulaşan ilk sistematik eser **er-Rummânî** (ö. 384/994). Câhiz'in *Nazmü'l-Kur'ân*'ı da kayıp — **doktrinin doğuş anı doğrudan tanıksız.**
- **Sarfe**: "Araplar taklit edebilirdi ama Allah engelledi." Nazzâm, Rummânî (yedi vecihten üçüncüsü), Ebû Müslim el-İsfahânî; **Şerîf el-Murtazâ münhasıran** savunuyor. Toriq'in tezi: sarfe dilsel i'câz'dan **önce gelen** bir katman değil, onunla **eşzamanlı bir rakip**.
- Doğuş nedenleri: Hıristiyan polemiği (Timotheos I: "Muhammed mucize göstermedi"), İbn er-Râvendî, rakip peygamber adayları, halku'l-Kur'an tartışması.

**Sonuç — ümmî ile aynı yapı:** *"Kur'an dilsel olarak taklit edilemez"* Kur'an'ın kendi açık iddiası değil, **3./9. yüzyıldan itibaren gelişen teolojik bir doktrindir**; ve erken dönemde Müslüman kelâmcıların bir kısmı bunu **reddediyordu** (sarfe). Bu argüman da bu projede kullanılamaz. **İkinci apolojetik sütun kendi tarafımızdan kaldırıldı.**

*(Karşı taraf, en güçlü hâliyle: Kermani, *Gott ist schön* — i'câz teorisi salt doktrinleşme değil, **en baştan metnin estetik etkisinden beslenmiş**tir; en erken resepsiyon anlatıları buna tanık. **Not: Kermani'ye doğrudan erişilemedi, Stewart'ın tanıtımı üzerinden.**)*

---

## E · DİLSEL KATMAN — burada iş tersine dönüyor

**van Putten (2020)'in bulgusu, Süryani-bağımlılık tezine karşı sert:**
> *"Süryanice'nin 'kuşkusuz Kur'ânî ödünçlemelerin en bereketli kaynağı' olmak şöyle dursun, **Kur'an'daki Aramîce sözvarlığı hiç de Süryanice görünmemektedir.**"*

Delil: *malakūt, malik, masǧid, zakariyā, mīkāʔīl* — hiçbiri Süryanice biçimlerden değil. Bunlar *bəḡaḏkəp̄aṯ* lenisyonu (MS 1.-3. yy) ve senkop (3. yy) **öncesinde** ödünçlenmiş **arkaik Aramîce**. Karşıt delil: gerçek Süryanice ödünçlemeler (*tilmīḏ*) lenisyon **gösteriyor**; Kur'ânî katman göstermiyor.

**Habeşçe katmanı fonetik olarak kesin:** *jahannam* < Ge'ez *gähännäm* (İbranice/Süryanice biçimlerden değil), *šayṭān* < Ge'ez *śäyṭan*, *ḥawāriyyūn*, *muṣḥaf*, *al-injīl*.

**van Putten (2022) — Hicaz için bağımsız delil.** *(Bu paragraf K-083'te birincil metinden düzeltildi; önceki hâli sayıları ve "hepsi" nitelemesini fazla sıkı veriyordu.)* Hemze kaybı hem imlâda hem **kafiyede** doğrulanıyor: kitabın §5.2 kafiye tablosu **altı lokus** veriyor ve bunlardan ikisi arşivin andığı Q 55:29 (*šān*) ile Q 19:74 (*wa-riyyā*)'dır; öbürleri Q 69:9 · Q 96:16 · Q 19:9,42,60,67 · Q 19:30 vd. Kafiye argümanının birincil kaynağı ayrıca **van Putten (2018), "Hamzah in the Quranic Consonantal Text", *Orientalia* n.s. 87**'dir.

**Düzeltme 1 — sayılar.** İzoglos tabloları **on iki morfolojik** (§4.17) ve **on üç fonolojik** (§5.14) satır taşıyor, yani 11+9 değil **12+13**. **Düzeltme 2 — "hepsi" fazla sert.** Fonolojik tabloda `iii-y -ē` **Necd'e** atfediliyor; `*āy > āʔ` ve emfatiklerin farenjealizasyonu **genel ʕarabiyye** olarak işaretli; `*Caʔaya > Cāʔa` ise *"Hicaz, ama Kureyş değil"*. van Putten kendi hükmünü yine de net veriyor ("Kur'an morfolojik ve fonolojik olarak Hicazîdir") ve istisnaları kendisi anıyor. **Düzeltme 3 — Ferrâ.** Arşiv "Ferrâ'nın Hicaz'a nispet ettiği durumlar QCT ile birebir örtüşüyor" diyordu; van Putten Ferrâ'nın *Luġât*'ını yoğun kullanıyor (286 atıf) **ama** en ünlü özellik olan hemze kaybı için açıkça şunu yazıyor: *"ne Sîbeveyhi ne Ferrâ bu kaybı Hicaz'a atfetmekte açık"*. **Düzeltme 4 — istisna.** Kelime sonu *-āʔ* bu genel kayıptan muaf görünüyor, *ʔ*'in fonetik izini koruyor. Sonucu: *"Kur'an'ın biçimlendiği yer için **güçlü ve bağımsız bir delil**: Hicaz."* Durie'nin Güney Levant önerisini ve Vollers'i açıkça reddediyor.

**Karşı taraf:** Kerr — *Allāh*'ın morfo-fonetiği "Hicaz'dan ziyade **Suriye-Filistin**'e işaret ediyor"; *zayt, ḫamr, zuǧāǧ* Suriye teması gösteriyor; Eski Güney Arabî ödünç kelimeler **şaşırtıcı derecede az**. **Not: Kerr Inârah çevresinden, van Putten'le doğrudan çelişiyor.** Rippin'in mekanizma itirazı duruyor: *"bütün bu sözvarlığı nasıl sızdı?"*

**Sinai'nin dengeli hükmü:** Süryani Hıristiyanlığının Kur'an için önemi doktrinel ve söz-öbeksel gözlemlerle gösterilebilir, **özellikle Süryanice ödünç kelimelerle teyit edilmeyi gerektirmez.**

---

## F · KATSAYI — küme "04 dil"

| Kalem | L | Gerekçe |
|---|---|---|
| van Putten: Hicazî lehçe delili | **+0,15** | E; hemze kaybı kafiyeyle teyitli (6 lokus), 12+13 izoglos; **K-083'te birincil metinden okundu ve düzeltildi** |
| Aramîce katman **arkaik**, Süryanice değil | **+0,15** | E; Süryani-bağımlılık tezinin dilsel ayağını zayıflatıyor |
| Stilometri | **0,00** | A; **ayırt edici gücü olmadığını kendimiz ölçtük** |
| İ'câz doktrini geç | **0,00** | D; argüman kaldırıldı, veri eklenmedi |
| Tür: önceki türlerin dönüştürülmesi | **−0,10** | C; benzersizlik iddiası karşılaştırmada erimiyor ama zayıflıyor. **K-098: Flowers ayağı okundu** (çekirdek dayandı; yazarın dn. 45'i bu çıkarıma şerh düşüyor). **K-105: Stewart ayağı da okundu** — aranan *JQS* 2022 değil, Klar cildindeki 70 sayfalık bölümü; çekirdek *"açıkça… kâhin türünden alır"* diye doğrulandı, ama **döngüsellik riski** (Stewart'ın kendi beyanı) ve **Blachère'in muhalefeti** kayda girdi. **✅ KALEM A SINIFINDAN ÇIKTI. Katsayı oynatılmadı** |

**`L₀₄₋dil = +0,165`** · `L₀₄₋sayısal = 0,00`

### Güncel toplam *(K-107'de yeniden üretildi)*

> ### ⚠ **BU TABLO K-012 DÖNEMİNDEN BERİ BAYATTI (K-107).**
> Eski hâli `03/05/11 = −0,500`, `06/07 = −0,365`, `TOPLAM = −0,530` ve **başabaş önsel %77,2** diyordu. Üçü de o günden bu yana değişti; **doksandan fazla karar boyunca kimse bu tabloya bakmadı.** Aynı tablo `06-07`de de duruyor ama orada *"TARİHSEL ARA DURUM"* diye bayraklanmıştı; burada bayrak konmamıştı. Sayılar aşağıda `sentez_hesap.py`'den yeniden üretildi.

| Küme | L |
|---|---|
| 01 metin aktarımı | +0,170 |
| 04 dil | +0,165 |
| 04 sayısal | 0,000 |
| 03/05/11 içerik paralelliği | **−0,345** |
| 06/07 biyografik | **−0,380** |
| 09 bilimsel temalar | **−0,420** |
| **TOPLAM** | **−0,810** |

`BF_eff = 0,155` → **başabaş önsel %86,6** *(mevcut kural; ayrıcalıklı nokta tahmin yoktur — K-025. Alt sınır **%85,6**.)*

> **Not:** eski tabloda `09 bilimsel temalar` satırı **hiç yoktu** — tablo altı kümeden beşini gösteriyordu. Bu yüzden toplamı yalnız bayat değil, **eksikti**.

## G · YÖNTEM UYARISI — çapraz küme korelasyonu
Hicaz-köken delili artık **iki kümede birden** görünüyor: 03/05/11'de Sinai'nin Habeşçe argümanı içinde, 04-dil'de van Putten'in lehçe argümanı olarak. Korelasyon indirimimiz **küme içi** çalışıyor, küme **arası** çalışmıyor. Bu yüzden van Putten kalemini +0,20 yerine **+0,15**'te tuttum. Bu, modelin bilinen bir zayıflığıdır ve arşive işlenmiştir.

## H · AÇIK UÇLAR
1. **Sadeghi'nin yöntemi kendi tasarımıyla test edilmedi.** Bizim ölçümümüz onu çürütmez.
2. Kermani'ye doğrudan erişilemedi.
3. Jeffery'nin madde sayısı (318) yalnızca Kerr'in beyanı; Mingana'nın yüzde dağılımı **doğrulanamadı, kullanılmamalı**.
4. Kur'an'ın kelime sayısı standart değil (Kerr: "3.000-7.000") — ödünç kelime oranı bu yüzden %6-10 gibi geniş bir aralıkta.
5. Şiir korpusu (`ashaar`) dönem etiketleri kaynakta verilmiş; bağımsız doğrulanmadı.
