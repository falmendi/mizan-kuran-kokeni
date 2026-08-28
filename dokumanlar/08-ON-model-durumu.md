---
title: "08-ÖN · Konsolide Model Durumu ve Bant Ön-Kaydı"
proje: kuran-analizi
bolum: "08"
tur: model
durum: hazir
tags: [model, kalem-tablosu]
aliases: ["model durumu", "kalem tablosu"]
frontmatter-karari: K-063
---

# 08-ÖN · Konsolide Model Durumu ve Bant Ön-Kaydı

**Amaç:** Bu dosya, modelin **tek devir noktasıdır**. Altı kümenin bütün kalemleri, katsayıları, belirsizlik bantları, kanıt dereceleri ve gerekçeleri burada. Bir oturum kapanırsa yeni oturum **yalnızca bu dosyayı** okuyup kaldığı yerden devam edebilir.

**Karşıladığı zorunlu iş:** İ-05 (K-006 gereği her kalem için belirsizlik bandı ön-kaydı).
**Hesap dosyası:** `model_durumu.py` (bu dosyanın yanında; `bayes_protokol.py`'yi kullanır).
**Tarih:** 2026-08-26 (rev. 3, **K-061** sonrası — 12c denetiminin D-01/D-02 kararları uygulandı). **Onay:** K-005 ve K-013/016 Faik'in devriyle Claude'da; K-004 **geri alındı** (K-012, Claude hatası); K-061 Faik'in "sen karar ver" devriyle Claude'da.

> ## ⚠ KANONİK KAYNAK BU DOSYA DEĞİL (K-020)
> **Kalem tablosunun tek doğruluk kaynağı `kalemler.py`'dir**, blok gerekçeleri `03-05-11-icerik-paralelligi.md` §F'de. **K-021'de §2 tablosu da `kalemler.py`'den yeniden üretildi** — artık güncel, ama yine de türetilmiş bir kopyadır: çelişki hâlinde `kalemler.py` esastır.
> Sayıları yeniden üretmek için: `python3 sentez_hesap.py`. `model_durumu.py` da artık `kalemler.py`'yi import eder — kendi kopyasını tutmaz.
> **Neden bu uyarı var:** bu dosya bir süre §3'te güncel toplamı, §4'te K-016 öncesi duyarlılık sayılarını taşıdı; yani kendi içinde çelişti. Yeni bir oturum bunu yakaladı ve K-020 olarak kaydedildi.

---

## 1 · BANT KURALI (önce ilan edildi, sonra uygulandı)

Bant elle seçilmiyor; **kanıt derecesinden türetiliyor**. Derece hem bandın *genişliğini* hem katsayının *büyüklük tavanını* belirler:

| Derece | Anlamı | Yarım genişlik | Büyüklük tavanı |
|---|---|---|---|
| **S** | Yerleşik; birden çok bağımsız birincil kaynak | ±0.10 | \|L\| ≤ 0.60 |
| **A** | Güçlü; hakemli, çekirdeği itiraz görmemiş | ±0.15 | \|L\| ≤ 0.50 |
| **B** | Uzmanlar arasında tartışmalı | ±0.25 | \|L\| ≤ 0.45 |
| **C** | Zayıf; tek kaynak, dolaylı, veya hipotez | ±0.15 | **\|L\| ≤ 0.15** |
| **D** | Elenmiş; argüman kalktı, veri eklenmedi | — | **L = 0, bant [0,0]** |

**Kuralın can alıcı noktası:** *zayıf bir kalem, hangi yöne çekilirse çekilsin büyük bir katsayı taşıyamaz.* İlk denememde bandı yalnızca genişlik olarak tanımlamıştım; o zaman C dereceli "Hicaz okuryazarlık kısıtı" kalemi +0.45'e kadar çıkabiliyordu — oysa dosyanın kendisi o kalemi "zayıf, H5'e dokunmuyor" diye niteliyor. Zayıflık, *katsayının sıfıra yakın ve belirsiz* olması demektir; *büyük olabileceği* değil. Tavan bu yüzden var.

> ### K-061 · BANT KONVANSİYONU İLAN EDİLDİ (12c denetimi, D-02)
> `KAYITLI` olmayan her bant **saf mekanik `L±h`**'tir; **tavan yalnız katsayıyı sınırlar, bant uçlarını kırpmaz** (K-028 ve K-047'nin fiilî emsali). 12c denetiminin bulduğu 6 uyumsuz bant (Imbert ters-etki · Tür dönüşümü · Recasting · Paralellik külliyatı · Âzar · Stein) mekanik değerlere çekildi; `KAYITLI` üçlü (Međedović · "Uygun vahiy" · 86:7) muaf.
> **Açık gerilim (İ-64, Faik'te; K-100'de hafifledi):** bu konvansiyonda C-derece bir kalem stres testinde ±0.25'e kadar çekilebiliyor (Stein üst ucu ~~+0.25~~ **K-100 sonrası +0.20**) — kuralın "zayıf kalem büyük değer taşıyamaz" ruhuyla gerilim. Alternatif (uç-kırpma) K-028/K-047 bantlarını geriye dönük değiştirirdi; tercih edilmedi ama açık soru olarak kayıtlı.

**Daha önce gerekçesiyle kaydedilmiş bantlara dokunulmadı** (aşağıda `KAYITLI`).

### ⚠ Post-hoc uyarısı — dürüstlük kaydı
Bu bantların **26'sı sonuç görüldükten sonra ilan edildi** (K-011 dönemindeki 31 kalemden). Ön-kayıt disiplininin ihlalidir; sayısal blokta yaptığımız gibi *önce* ilan edilmeleri gerekirdi. Riski azaltmak için tek savunma, bandın elle değil **mekanik bir kuralla** türetilmiş olmasıdır — ama bu, kuralın kendisinin sonuca bakılarak seçilmediğini garanti etmez. **Bundan sonraki her yeni kalemin bandı, katsayısıyla aynı anda ve veriyi görmeden ilan edilecektir.**

---

## 2 · KONSOLİDE KALEM TABLOSU

*(Bantlar K-061 mekanik konvansiyonunda; toplam **34 kalem**, 9'u [0,0] bantlı — 12c D-03 düzeltmesi: önceki "31 kalem" ifadesi K-016 öncesinden kalmaydı.)*

### Küme `01 metin aktarımı` → **L = +0.170**
| Kalem | L | Bant | Der. | Kaynak |
|---|---|---|---|---|
| C14 + rasm istikrarı / tek yazılı arketip | +0.20 | [+0.05, +0.35] | A | van Putten (B1), Sidky (B2) |
| Ṣanʿāʾ C-1 non-Uthmânî varyantları | −0.10 | [−0.20, 0.00] | S | Sadeghi & Goudarzi |
| Grafiti: anlam varyantı sıfır; 24 sure; K. Ürdün %8 | +0.15 | [−0.10, +0.40] | B | Imbert, *Arabica* 47 (2000) |
| Grafiti: peygamberî figür gelişimi + biçim varyantları | −0.10 | [−0.35, +0.15] | B | CRAI 2013 G2, REMMM 2011 G5 |
| Imbert'in ters-etki hipotezi | −0.05 | [−0.20, +0.10] *(K-061)* | C | Imbert 2000, §5 |

### Küme `04 dil` → **L = +0.165**
| Kalem | L | Bant | Der. | Not |
|---|---|---|---|---|
| van Putten: Hicazî lehçe delili | +0.15 | [0.00, +0.30] | A | 20 izoglos, hemze kaybı kafiyeyle teyitli |
| Aramîce katman **arkaik**, Süryanice değil | +0.15 | [0.00, +0.30] | A | Süryani-bağımlılık tezinin dilsel ayağını zayıflatıyor |
| Stilometri | 0.00 | [0, 0] | A | **Ayırt edici gücü olmadığını kendimiz ölçtük** (Buhtürî 0,947 ≈ çok-şair 0,946) |
| İ'câz doktrini geç | 0.00 | [0, 0] | D | Argüman kaldırıldı, veri eklenmedi |
| Tür: önceki türlerin dönüştürülmesi | −0.10 | [−0.25, +0.05] *(K-061)* | C | Benzersizlik iddiası erimiyor ama zayıflıyor |

### Küme `04 sayısal` → **L = 0.000**
| Kalem | L | Bant | Der. | Not |
|---|---|---|---|---|
| Ön-kayıtlı test + pertürbasyon stres testi | 0.00 | [0, 0] | **S** | **Modelin en sağlam kalemi.** Ön-kayıt donduruldu, dört metne uygulandı, %25.8 bozulmada bile p=0.747 |

### Küme `03/05/11 içerik paralelliği` → **L = −0.345** *(K-047)*
| Kalem | L | Bant | Der. | Not |
|---|---|---|---|---|
| Paralellik külliyatı — kova 3 (taban oran +0.10 ve ortak-hata tavanı +0.20 **içinde**) | −0.30 | [−0.55, −0.05] *(K-061)* | B | `03c` §1; kova 4'ün mekanizma şartı "gösterilmiş" değil |
| Sistematik teolojik yeniden düzenleme (*recasting*) | −0.10 | [−0.25, +0.05] *(K-061)* | C | C5-C6 ayakta; D10'un metin-içi kısmı ayakta |
| Âzar adının İbranice *Eliʿezer*'den türemesi | −0.10 | [−0.25, +0.05] *(K-061)* | A | F.7 — D10'un ters-atıfı düzeltildi (K-018) |
| Dye: Q19 provenans + tetralemma/formation | −0.15 | [−0.40, +0.10] | B | F.3 + F.6 + EK2 (K-047: İ-54 birincil okuma; bant mekanik B → ±0.25, İ-58 kapandı) |
| Sinai karşı-hücumu | +0.15 | [0.00, +0.30] | A | EK §7 + K-044/K-046 |
| Gilliot: informant/targum tezi | −0.15 | [−0.40, +0.10] | B | `03b` F; resepsiyon K-018'de doğrulandı |
| **Tektanrıcı ortam: organik yayılım mekanizması belgelendi** | **+0.15** | [0.00, +0.30] | **A** | EK §7 + **K-028** (Al-Jallad & Sidky 2026, birinci elden) |
| **Ayrıntılı İncilî anlatının kanalı: mekanizma GÖSTERİLMİYOR** | **−0.05** | [−0.20, +0.10] | **C** | **K-028** — aynı makalenin kendi kapsam sınırı; A kaleminin tavanı |
| Yazılı Arapça Hıristiyan kanalı belgelenmemiş | +0.10 | [−0.15, +0.35] | B | F.1; Tamer |
| "Hata/karışıklık" konumunun terki | 0.00 | [0, 0] | — | F.2 — `03b`'nin +0.10 önerisi reddedildi |

> **K-061 eşitlik notu:** Dye (−0.15) ile Sinai (+0.15) aynı kaynak grubunda ve mutlak değerce **tam eşit** (K-047'nin yarattığı durum). Kaynağa-göre kuralda baskınlık eşitliği artık **ortalama kuralıyla** çözülüyor (`bayes_protokol.grup_L`); grup değeri 0.000. 12c denetimi bulana kadar değer, ilan edilmemiş liste sırasına bağlıydı (−0.105).

*(K-021: bu alt tablo K-016 öncesi 7 kalemi taşıyordu. `kalemler.py`'den yeniden üretildi; dereceler ve gerekçeler `03-05-11-icerik-paralelligi.md` §F'den. Diğer beş kümenin tabloları zaten güncel.)*

### Küme `06/07 biyografik` → **L = −0.380** *(K-100)*
| Kalem | L | Bant | Der. | Not |
|---|---|---|---|---|
| Ümmî: hiçbir yöne kanıt vermiyor | 0.00 | [0, 0] | A | Anlam kilidi. **Apolojetik bir sütun kendi tarafımızdan kaldırıldı** |
| Hicaz okuryazarlık kısıtı (Stein) | **+0.05** | **[−0.10, +0.20]** *(K-100; mekanik C, ±0.15)* | C | H1/H3'ü zorluyor, **H5'e dokunmuyor**. **K-100 (Faik'in kararı):** birincil metin K-099'da okundu; Stein'ın kendi sonucu Mekke/Medine'de okuryazarları *"epeyce makul"* buluyor ve Yahudi/Hıristiyan cemaatlerine bağlıyor → **+0.10 → +0.05** |
| Sözlü kompozisyon kapasitesi (Međedović) | **−0.35** | **[−0.60, −0.15]** `KAYITLI` | B | 13.326 dizelik icra ampirik olarak belgeli |
| Aleyhte pasajlar / samimiyet | 0.00 | [−0.15, +0.15] | A | **H5 karşısında atıl** — H5 samimiyeti zaten içeriyor |
| "Uygun vahiy" (33:37, 33:50, Buhârî 4788) | **−0.25** | **[−0.50, −0.10]** `KAYITLI` | B | Görke 2018 popüler versiyonu çürütüyor; 33:50 metinde kalıyor |
| Kaynak temeli (Peters) | 0.00 | [0, 0] | A | Simetrik |
| Patolojik model elendi (Aziz 2020) | +0.10 | [−0.15, +0.35] | B | Doğal modelin bir alt-varyantı düştü |

### Küme `09 bilimsel temalar` → **L = −0.420**
| Kalem | L | Bant | Der. | Not |
|---|---|---|---|---|
| Embriyoloji şeması dönemde mevcut | −0.30 | [−0.45, −0.15] | A | Galen + Sergius 536 + Talmud; 11d Soranos'la teyit etti |
| Kilitli kozmoloji dönemin YD kozmografyasını paylaşıyor | −0.30 | [−0.45, −0.15] | A | 18:86, 65:12, 67:5, 88:20, 55:19, 21:30; 11d bin yıllık zincir kurdu |
| Sekiz iddia kova C/B — **Kova A üç metinde de 0** | 0.00 | [0, 0] | S | 11 numaralı kontrolün taban oranı |
| 86:7 anatomik uyuşmazlık | **−0.10** | **[−0.30, 0.00]** `KAYITLI` | B | Tür indirimi uygulanmış |
| Bucaille/Moore + yöntemsel asimetri | **0.00** | [0, 0] | A | **K-005 — Faik'in devriyle uygulandı** (önce −0.10; 12c: bu satır bir süre yanlışlıkla "ONAY BEKLİYOR" taşıdı) |
| Ḳatâde'nin gelenek-içi yasağı | 0.00 | [0, 0] | S | Üç gelenekte de muadili var → ayırt edici değil |

---

## 3 · TOPLAM

| Küme | Ham toplam | Korelasyon indirimli **L** |
|---|---|---|
| 01 metin aktarımı | +0.100 | **+0.170** |
| 04 dil | +0.200 | **+0.165** |
| 04 sayısal | 0.000 | **0.000** |
| 03/05/11 içerik paralelliği | — | **−0.345** ← K-016 uzlaştırma + K-047 (Dye −0.15) |
| 06/07 biyografik | −0.450 | **−0.380** |
| 09 bilimsel temalar | −0.700 | **−0.420** |
| | | **TOPLAM = −0.810** (mevcut kural) · aralık **[−1.300, −0.775]** *(K-100)* |

| Kural | `L` | Başabaş önsel |
|---|---|---|
| İşarete göre ayrık | −0.775 | **%85,6** |
| Mevcut (baskın+0.3·Σ) | −0.810 | %86,6 |
| Kaynağa göre gruplu | −0.915 | %89,2 *(K-100; K-061 öncesi −0.970/%90,3 sıra artefaktıydı)* |
| Ham toplam | −1.300 | %95,2 |

**İşaret dördünde de korunuyor.** Ayrıcalıklı bir nokta tahmin **yoktur** (K-025). Tek sayı zorunlu olduğunda kullanılacak ifade **"alt sınır %85,6"**dır (K-100; K-047'den K-099'a kadar %85,2 idi) — *nokta tahmin* değil.

*(bkz. §4-EK ve `03-05-11` §F)*

---

## 4 · DUYARLILIK — dört ayrı test

### 4.1 Tornado (küme çıkarma)
Hiçbir küme çıkarıldığında işaret dönmüyor. **En etkilisi 09** (çıkarılırsa toplam −0.375), sonra 06/07 (−0.430), sonra 03/05/11 (−0.450). *(12c D-06 düzeltmesi: önceki satır K-016 dönemi değerlerini taşıyordu ve "en etkilisi 03/05/11" diyordu — güncel tabloda doğru değil. Tornado ile küme-bazlı düşmanca [§4.5] farklı testlerdir; kırılganlık hükmü §4.5'ten gelir.)*

### 4.2 ρ duyarlılığı — `01b` şeffaflık notunun cevabı
`01b`'de kaydedilen uyarı: korelasyon indirimi (ρ=0.3) küme içindeki **karşıt** kanıtı da bastırıyor. Test edildi:

| ρ | 0.00 | 0.15 | **0.30** | 0.50 | 1.00 (ham toplam) |
|---|---|---|---|---|---|
| Toplam L | −0.600 | −0.705 | **−0.810** | −0.950 | −1.300 |
| Başabaş önsel | %79.9 | %83.5 | **%86.6** | %89.9 | %95.2 |

**Sonuç: ρ tüm aralıkta işareti korumakla birlikte, K-018 sonrası liste ile duyarlılık ARTTI** — başabaş önsel %79,9 ile %95,2 arasında geziniyor (K-016 öncesi %86-90'dı; K-047 ile yeniden koşuldu). Sebep: uzlaştırma sonrası küme içi kalem sayısı arttı ve karşıt yönlü kalemler çoğaldı, dolayısıyla indirim daha çok şeyi bastırıyor. **İşaret hiçbir ρ'da dönmüyor** ama "ρ hiç fark etmiyor" hükmü **artık geçerli değil** — düzeltildi (İ-18).

### 4.3 Monte Carlo — kalemler bandı içinde bağımsız, n=200.000
- Ortanca L = **−0.933**
- %5–%95 aralığı = **[−1.606, −0.185]**
- Başabaş önsel %5–%95 = **[%61.6, %97.7]** *(K-100)*
- **P(işaret döner) ≈ %1,6** (K-100 sonrası; dört kuralda **%0,39–1,63**: mevcut 1,63 · işarete 0,47 · kaynağa 1,08 · ham 0,39) — *(üç haneli rakam yayınlanmaz [K-020]; K-047 değeri ≈%2,2 / %1,00–2,20, K-046 değeri ≈%1,7, K-028 değeri ≈%2,6 idi. K-061'in mekanik bantları gürültü marjını GENİŞLETTİ; **K-100 onu yeniden daralttı** — Stein kalemi +0.10'dan +0.05'e indi, H6 ucu +0.25'ten +0.20'ye çekildi.)*

*Varsayım:* kalemler bağımsız. Bu **iyimser** taraftır — sistematik bir eğilimim varsa kalemler bağımsız değildir. *(12c gözlemi: [0,0] bantlı 9 kalem MC'ye hiç varyans taşımıyor; "argüman kalktı" kalemleri için doğru tasarım, Ümmî/Peters gibi gerçek-belirsizlik-simetrik kalemlerde hafif iyimserlik payı — sentez §6 sınırlar listesinde.)*

### 4.4 Sistematik eğilim — kötümser taraf
Tek bir ortak sapma katsayısı `b`, **34 kalemin hepsine aynı anda** uygulanıyor (`b=1` → her kalem H6 ucunda; [0,0] bantlı 9 kalem tanımı gereği sapamaz, fiilen sapan 25 kalemdir):

| b | 0.00 | 0.20 | 0.30 | **0.3750** | 0.40 | 0.60 | 1.00 |
|---|---|---|---|---|---|---|---|
| L | −0.810 | −0.420 | −0.225 | **≈0** | +0.257 | +0.983 | +1.805 |
| Başabaş önsel | %86.6 | %72.5 | %62.7 | **%50** | %35.6 | %9.4 | %1.6 |

**Bu kuralda işaret dönme eşiği `b* = 0.3750`** (K-061; **K-100'de de 0.3750**) — ama K-022 md. 2 gereği süreksiz kuralın eşiği YAYINLANMAZ; yayın değeri geçişi düzgün iki kuraldan gelir: **`b* ≈ 0.30`, aralık [0.30, 0.32]** (§5 md. 2; K-100). Sonucun tersine dönmesi için bandı sıfırdan geniş 25 kalemin her birinde, aynı yönde, **bandın %30–38'i kadar** (kurala göre) sistematik sapma gerekiyor.

**Eşik kurala göre değişiyor** (K-021'de bulundu; değerler K-061 sonrası, `sentez_hesap.py` §3):

| Kural | `b*` | b boyunca en büyük sıçrama |
|---|---|---|
| Mevcut | 0.3750 | **süreksiz** (0.3346) |
| İşarete göre ayrık | **0.3223** | 0.0003 (düzgün) |
| **Kaynağa göre gruplu** | **0.2418** | **süreksiz** (0.1753) |
| Ham toplam | **0.2955** | 0.0004 (düzgün) |

**KARAR (K-022; K-028, K-046, K-047 ve K-061'de güncellendi):** `b*` tek sayı olarak raporlanmaz. Yayında **`b* ≈ 0.30`**, düzgün iki kuralda **[0.30, 0.32]** *(K-100; önceki ≈0.28 / [0.28, 0.32])* (süreksiz kuralların eşikleri kendi sıçramaları yüzünden raporlanmaz — K-022 md. 2). **Mevcut kural eşik tahmininde kullanılmaz.** *(K-025 sonrası not: mevcut kural `L` için de ayrıcalıklı değil; dört kural birlikte raporlanıyor. Tarihçe: K-016 öncesi eşik 0.50; yayınlanan 0.34 ızgara artefaktıydı [K-021]; K-047 değerleri 0.3096/0.2809, K-061 değerleri 0.3161/0.2841 idi.)*

### 4.5 Küme bazlı düşmanca — **birincil ve ikincil kırılganlık**

| Tek başına H6 ucuna çekilen küme | Mevcut | İşarete göre | Kaynağa göre | Ham |
|---|---|---|---|---|
| 01 metin aktarımı | −0.385 | −0.280 | −0.315 | −0.350 |
| 04 dil | −0.555 | −0.450 | −0.520 | −0.800 |
| 04 sayısal | −0.810 | −0.775 | −0.915 | −1.300 |
| **03/05/11 içerik paralelliği** | **+0.185** | **+0.080** | **+0.640** | **+0.500** |
| 06/07 biyografik | −0.050 | −0.190 | **+0.055** | −0.400 |
| 09 bilimsel temalar | −0.570 | −0.535 | −0.570 | −0.850 |

> **K-025 · K-013'ün bir hükmü düştü.** K-013 *"kırılganlık azalmıyor, yer değiştiriyor… işarete duyarlı kuralda hiçbiri kolayca çeviremiyor"* demişti. Bant-duyarlı testte **yanlış çıktı: `03/05/11` DÖRT KURALIN DÖRDÜNDE DE işareti çeviriyor.** K-002 ve K-009'un "projenin gerçek yükü `03/05/11`'dedir" hükmü böylece güçlendi.
>
> **K-061 · İKİNCİL KIRILGANLIK bulundu:** mekanik bantlar + eşitlik kuralıyla **`06/07` yalnız kaynağa-göre kuralda çeviriyor (K-061'de +0.105; **K-100 sonrası +0.055** — kırılganlık YARIYA İNDİ ama kalktı değil)** — sürücüleri Stein'ın C-bandı üst ucu (K-100 sonrası +0.20) ve patolojik-model B bandı (+0.35); iki kararın bileşkesi (yalnız bant değişikliğiyle tam 0.000 bıçak sırtı, yalnız eşitlik kuralıyla +0.005 kıl payı). Emsal: K-013'ün kaba testinde de aynı küme aynı kuralda çeviriyordu. **Güncel kırılganlık hükmü:** *birincil nokta `03/05/11` (dört kuralın dördünde, kural-bağımsız); ikincil nokta `06/07` (yalnız kaynağa-göre, kural-bağımlı).*

---

## 4-EK · TOPLAMA KURALI DUYARLILIĞI (K-013 · 2026-08-25)

**Soru:** Kuralı değiştirmek bizi daha doğru sonuca götürür mü?
**Cevap: Hayır. Ortada yaklaşılacak bir doğru cevap yok — her kural bir yaklaştırmadır.** Doğru hamle kural seçmek değil, **kural seçimini de bir duyarlılık boyutu saymak** (ρ'da yaptığımız gibi).

### Dört kural, aynı kalemler (kanonik tablo — `kalemler.py`; K-061 sonrası)

| Küme | Mevcut<br>(baskın+0.3·Σ) | İşarete göre<br>ayrık | Kaynağa göre<br>gruplu | Ham toplam<br>(indirim yok) |
|---|---|---|---|---|
| 01 metin aktarımı | +0.170 | +0.100 | +0.275 | +0.100 |
| 04 dil | +0.165 | +0.095 | +0.095 | +0.200 |
| 04 sayısal | 0.000 | 0.000 | 0.000 | 0.000 |
| 03/05/11 içerik | −0.345 | −0.240 | −0.345 | −0.450 |
| 06/07 biyografik | −0.380 | −0.310 | −0.450 | −0.450 |
| 09 bilimsel temalar | −0.420 | −0.420 | −0.490 | −0.700 |
| **TOPLAM L** | **−0.810** | **−0.775** | **−0.915** | **−1.300** |
| **Başabaş önsel** | **%86.6** | **%85.6** | **%89.2** | **%95.2** |

> **⚠ K-021 düzeltmesi.** Bu tablo K-020'ye kadar `kural_karsilastirma.py`'nin **kendi kopyasından** üretiliyordu ve o kopya **K-016 öncesi** durumda kalmıştı. Betik artık `kalemler.py`'yi import ediyor; dört kural da `sentez_hesap.py` §1 ile birebir aynı.
> **⚠ K-061 düzeltmesi.** Kaynağa-göre sütunu, K-047'nin yarattığı Dye/Sinai mutlak-değer eşitliğinde **liste sırasına** bağlıydı (−0.970/%90,3 ile −0.760/%85,2 arasında sıra artefaktı). Eşitlik kuralı (ortalama) ilan edildi; değer o tarihte **−0.865/%88,0** oldu. *(K-100 sonrası güncel değer **−0.915/%89,2**.)*

> **`L ∈ [−1.300, −0.775]` · başabaş önsel `∈ [%85.6, %95.2]` · işaret dört kuralda da korunuyor.** *(K-100; `sentez_hesap.py` §1. Önceki: `[−1.250, −0.760]` / `[%85.2, %94.7]`, K-047'den K-099'a.)*

### Neden hiçbiri "doğru" değil — iki farklı korelasyon türü var

1. **Kaynak korelasyonu:** iki kalem aynı külliyattan geliyor (grafiti verisinden hem "+0.15 anlam varyantı sıfır" hem "−0.10 biçim varyantları" — tek gözlem, iki okuma).
2. **Çıkarımsal korelasyon:** iki kalem farklı veriden geliyor ama **aynı sonucu** destekliyor (paralellik külliyatı ve Dye'ın provenans argümanı; ikisi de "içerik başka yerden geldi" diyor).

- **Mevcut kural** (2)'yi kabaca ele alıyor (yalnız bir büyük kalem tam sayılıyor) ama indirimi **karşıt yöndeki** kanıta da uyguluyor — kavramsal hata.
- **İşarete göre ayrık kural** o hatayı düzeltiyor ama (1)'i tamamen kaybediyor.
- **Kaynağa göre gruplu kural** (1)'i doğru ele alıyor ama (2)'yi kaybediyor.

**Hiçbiri iki korelasyon türünü aynı anda taşımıyor.** Doğru çözüm kalem çiftleri arasında bir korelasyon matrisi ilan etmek olurdu — ama o matrisin girdileri de tahmin olurdu. Kazanç yok.

### KARAR (K-013 · Faik'in devriyle Claude)
**Tek kural seçilmiyor.** Bölüm çıktısı, dört kuralın ürettiği **aralık** olarak raporlanır.

> **⚠ K-025 · bu kararın kaçağı kapatıldı.** K-013 doğru hükmü verip hemen ardına *"nokta tahmin gerektiğinde mevcut kural kullanılır"* eklemişti. Varsayım oradan geri sızdı ve **"nokta tahmin %86,6" yayınlanan raporun manşetine çıktı**. **Ayrıcalıklı nokta tahmin kaldırıldı.** Dört değer birlikte raporlanır; tek sayı zorunluysa **"alt sınır"** yazılır (K-100 sonrası **%85,6**), *nokta tahmin* değil.

### Bunun K-009'a etkisi
*(Tarihsel bölüm — kaba testin karşılaştırılabilirliği K-021'de bozuldu; bant-duyarlı hâli [§4.5] esastır. Güncel hüküm §4.5 ve §5 md. 3'tedir.)*

---

## 5 · SAĞLAMLIK KARARI

**Üç katmanlı hüküm (K-061 sonrası):**

1. **Gürültüye karşı sağlam — güçlendi.** Bağımsız belirsizlik altında işaretin dönme olasılığı mevcut kuralda **≈%1,6**; dört kuralda **%0,39–1,63** *(K-100; önceki ≈%1,8 ve %0,52–1,83)*. **Yayınlanan rakam dördünün en kötümseri.**
2. **Sistematik eğilime karşı sağlam — eşik kurala bağlı.** İşaretin dönmesi için bandı sıfırdan geniş **25 kalemin** hepsinde aynı yönde, bandın yaklaşık **üçte biri** kadar sapma gerekiyor; **geçişin düzgün olduğu kurallarda eşik %28–32** (K-061). Bu, tek tek hataların değil, **yöntemsel bir yanlılığın** eşiğidir. Mevcut ve kaynağa-göre kuralların eşikleri kendi süreksizlikleri yüzünden raporlanmaz (K-022).
3. **Kırılganlık: birincil nokta `03/05/11` — kural-bağımsız; ikincil nokta `06/07` — kural-bağımlı.** `03/05/11` tek başına bandının H6 ucuna çekildiğinde **dört kuralın dördünde de** işaret dönüyor (K-100 sonrası **+0.170/+0.065/+0.590/+0.450**). `06/07` yalnız kaynağa-göre kuralda çeviriyor (**K-100 sonrası +0.055**; K-061'in bulgusu +0.105 idi, §4.5). Diğer dört küme hiçbir kuralda çeviremiyor.

**Karar: `KOŞULLU SAĞLAM`** (K-022'de kondu; K-047 ve K-061'de korundu). Sonuç, `03/05/11` kümesinin katsayılarına dayanıyor — K-002'nin öngörüsü ("projenin gerçek yükü 03/05/11'dedir") sayısal olarak doğrulanmış durumda; kalan araştırma emeğinin ağırlığı bu kümeye verilmelidir. Kanonik tablodaki belirleyici kalemler: *paralellik külliyatı* (−0.30), *Dye Q19 provenans* (−0.15, K-047), *Gilliot informant/targum* (−0.15), *Sinai karşı-hücumu* (+0.15).

---

## 6 · KARAR DURUMU (eski "onay bekleyenler" tablosunun düzeltilmiş hâli — 12c)

| Karar | Durum |
|---|---|
| K-004 | **Geri alındı** (K-012) — teşhis yanlıştı |
| K-005 | **Uygulandı** (Faik'in devriyle, Claude'un takdiriyle — karar kaydında şerhli) |
| K-006 | **Uygulandı** (yöntem düzeltmesi) |
| K-061 | **Uygulandı** (Faik'in "sen karar ver" devriyle; ayrı dosyada — `12-K061-esitlik-ve-bant-karari.md`; masaüstü senkronunda karar kaydına taşınacak) |

*(Bu bölüm uzun süre K-004/005/006'yı "ONAY BEKLİYOR" gösteriyordu — 12c bayatlık bulgusu; düzeltildi.)*

## 7 · İŞ SIRASI — güncel kaynak

**Bu bölümün eski listesi K-017 öncesinden kalmaydı (12c).** Güncel iş listesi **`12-arsiv-karar-kaydi.md`'nin açık iş listesi + K-059 eşik kuralı + 12c/K-061'in masaüstü senkron listesi**dir. Buradan yönetilmez.

## 8 · DEVİR NOTU (yeni oturum için)

Bir oturum kapanırsa: **`kalemler.py` + `bayes_protokol.py` + `sentez_hesap.py` yeter** — bu üçü modelin tamamını taşır ve `python3 sentez_hesap.py` bütün sayıları yeniden üretir. Gerekçeler için `03-05-11-icerik-paralelligi.md` §F ve `12-arsiv-karar-kaydi.md` (+ geçici olarak `12-K061-esitlik-ve-bant-karari.md`). `model_durumu.py` bütün kalemleri ve bantları kod olarak taşır; `python3 model_durumu.py` tabloyu, dört duyarlılık testini ve Monte Carlo'yu yeniden üretir. Container'daki korpus dosyaları kaybolur ama **sayısal blok kapandığı için gerekmiyor**; raporu artifact olarak yayında.
