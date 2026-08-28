# Kur'an Analizi — Açık Araştırma Arşivi

**Sürüm: v0.9.0 (durum bayraklı erken yayın) · 2026-08-28 · Lisans: CC BY 4.0 (dokümanlar) + MIT (betikler) · DOI: _Zenodo sürümüyle eklenecek_**

Kur'an'ın kökenine dair altı kanıt kümesinin — metin aktarım tarihi, dilsel yapı, sayısal yapı, içerik paralelliği, biyografik imkânlar, bilimsel temalar — **ön-kayıtlı, karar-defterli ve bağımsız denetimden geçmiş Bayesçi tartımı**. Bu bir kitap değil, bir **denetlenebilir kanıt arşividir**: her katsayının gerekçesi, her kararın kaydı, her hesabın betiği buradadır ve tek komutla yeniden üretilir.

> **Okumaya nereden başlamalı:** `dokumanlar/08-10-sentez.md` (nihai sentez) → `dokumanlar/08-ON-model-durumu.md` (tam kalem tablosu ve duyarlılık testleri) → `dokumanlar/12-arsiv-karar-kaydi.md` (K-001'den K-128'e bütün kararlar, gerekçeleriyle).

---

## Bu çalışma ne iddia ediyor — ve ne ETMİYOR

Bu ayrımı baştan koymak, arşivin çalışma sözleşmesinin (çift taraflı titizlik; karar K-042) gereğidir:

1. **Ölçtüğü şey:** belirli bir metnin **tarihsel açıklanabilirliğidir** — altı açıklama modeli (H1 tek-yazar bilinçli üretim · H2 sözlü sentez/Geç Antik edinim · H3 doğrudan metinsel bağımlılık · H4 kolektif üretim + geç redaksiyon · H5 deha + samimi öznel deneyim · H6 aşkın kaynak) karşısında kanıtın hangi yöne, ne kadar bastırdığı.
2. **Ölçmediği şey:** **Tanrı'nın varlığı.** Metafizik soru veriyle kapanmıyor; **önselle** kapanıyor, ve önsel okuyucunundur. Bu arşiv nihai bir yüzde ilan etmez.
3. **Sonuç "Kur'an uydurmadır" DEMEK DEĞİLDİR.** "Uydurma" iddiasının teknik biçimleri (H1, H3, radikal H4) tam da bu çalışmanın verisiyle **zayıflayan/elenen** modellerdir. Ayakta kalan doğal model (H2+H5) **aldatma içermez**.
4. Katsayılar **duyarlılık parametresidir, ölçülmüş frekans değildir**; bütün sınırlar `08-10-sentez.md` §6'da ("dürüst liste") ilan edilmiştir.

---

## Nihai hesap (K-061 durumu)

Ayrıcalıklı nokta tahmin yoktur (K-025); dört toplama kuralı birlikte raporlanır. Pozitif `L` = H6 lehine, negatif = doğal modeller lehine (log₁₀).

| Toplama kuralı | `L` | Başabaş önsel |
|---|---|---|
| İşarete göre ayrık | −0.775 | **%85,6** |
| Mevcut (baskın + 0.3·Σ) | −0.810 | %86,6 |
| Kaynağa göre gruplu | −0.915 | %89,2 |
| Ham toplam (indirim yok) | −1.300 | %95,2 |

**Okunuşu:** eldeki tarihsel veri, metni H2+H5 ile açıklamayı H6 ile açıklamaktan kurala göre **yaklaşık 6 ilâ 18 kat daha az zorlar**. Masaya önseli **%85,6'nin üzerinde** gelen okur, kural seçiminden bağımsız olarak veriden sonra da %50'nin üstünde kalabilir. Tek sayı zorunluysa yalnız **"alt sınır %85,6"** yazılır — nokta tahmin değil.

**Sağlamlık:** işaret dört kuralda da korunur; Monte Carlo'da (n=200k) işaretin dönme olasılığı en kötümser kuralda **≈%1,6**. **Karar: KOŞULLU SAĞLAM.** Kırılganlıklar açıkça kayıtlıdır: **birincil** — `03/05/11` içerik-paralelliği kümesinin düşmanca katsayıları dört kuralın dördünde de işareti çevirir (sonuç bu kümenin katsayılarına yaslanır); **ikincil** — `06/07`, yalnız kaynağa-göre kuralda (**+0.055**; K-100 öncesi +0.105).

### Asıl bulgu: veri, doğal modellerin KENDİ ARASINDA karar verdi

| Model | Hüküm |
|---|---|
| H1 · "Muhammed uydurdu" | **Zayıfladı** (aleyhte pasajlar, okuryazarlık kısıtı) |
| H3 · "Tevrat ve İncil'den derlendi" | **Büyük ölçüde elendi** — dört taramada ortak hata sıfır; doğrudan kopyalama hiçbir satırda gösterilemedi |
| H4 · radikal biçim (geç kolektif üretim) | **Elendi** (tek erken arketip 644-655; ~400 grafitide anlam varyantı yok) |
| H2+H5 · sözlü edinim + deha + samimi deneyim | **Ayakta — en çok desteklenen**; aldatma içermez |
| H6 · aşkın kaynak | **Elenmedi; ama ayırt edici öngörüsü bulunamadı** (sekiz "bilimsel mucize" iddiasının hiçbiri altı adımlı anlam kilidinden geçmedi) |

---

## Yeniden üretim

**1 · Nihai hesap (korpus gerektirmez, saniyeler sürer):**

```bash
cd betikler && python3 sentez_hesap.py
```

Beklenen ilk satırlar: `TOPLAM L  -0.810 -0.775 -0.915 -1.300` · `Basabas onsel 86.6% 85.6% 89.2% 95.2%`. Python 3.10+, yalnız standart kütüphane. Kalem tablosunun **tek doğruluk kaynağı `betikler/kalemler.py`**'dir (K-020); markdown tabloları ondan türetilmiştir, çelişkide betik esastır.

**2 · Sayısal-yapı testleri (korpus gerektirir):** 14 betik (`parse.py`, `aile_*.py`, `stilo*.py`, `stres.py`, `surum.py`, `norm_test.py`, `ek*.py`, `tani.py`) kamuya açık kaynaklardan yeniden kurulan bir `corpora.pkl` ister: Kur'an (tanzil.net + api.alquran.cloud) · Yunanca Yeni Ahit (SBLGNT/MorphGNT) · Tanah (WLC, `openscriptures/morphhb`; MAM, Sefaria API) · Buhârî kontrol korpusu (açık hadis korpusları) · klasik Arap şiiri (HuggingFace `arabic_poetry`). Normalizasyon `dokumanlar/04-sayisal-on-kayit.md`'deki ön-kayda bağlıdır — **değiştirilirse ön-kayıt ihlal edilir**.

---

## Arşiv haritası

| Bölüm | Dosyalar |
|---|---|
| Sözleşme ve yöntem | `00-cekirdek-instruction.md` · `00-yontem-el-kitabi.md` |
| 01 · Metin aktarım tarihi | `01-ham-veri-metin-tarihi.md` · `01b`/`01c` (Imbert grafiti) · `01d` (Little 2025) |
| 03/05/11 · İçerik paralelliği | `03-05-11-icerik-paralelligi.md` (ana envanter) · `EK`-`EK5` (birincil kaynak okumaları) · `03b` (Almanca/Fransızca tarama) · `03c` (kırmızı takım) |
| 04 · Dilsel ve sayısal yapı | `04-sayisal-on-kayit.md` (ön-kayıt) · `04b` · `04c` |
| 06/07 · Biyografik imkânlar | `06-07-biyografik-imkanlar.md` |
| 08/10 · Model ve sentez | `08-ON-model-durumu.md` · `08-10-sentez.md` |
| 09 · Bilimsel temalar | `09-bilimsel-temalar-embriyoloji.md` |
| 11 · Simetri kontrolleri | `11-simetri-kontrolu-sentez.md` · `11-EK` · `11b` · `11c` · `11d` · `11e` |
| 12 · Kararlar, kaynakça, denetim | `12-arsiv-karar-kaydi.md` (**128 karar**) · `12b-kaynakca-ve-dogrulanmamis-kaynaklar.md` · **`12d-okuma-kaydi.md`** · `12c-bagimsiz-denetim-2026-08-26.md` |
| Okur sürümü | `13-okur-surumu.md` — çalışmanın tek-belge okur anlatımı |
| Betikler ve çıktılar | `betikler/` (22) · `sonuclar/` (4 JSON) |
| Web | `index.html` — **Mizan portalı**, arşivin tek web kapısı (16 sayfa; K-074/K-075) |

---

## Sürüm durumu: v0.9 — neden "erken", neyi bekliyor

Dosya-bazlı durum bayrakları **`DURUM.md`**'dedir. Özet: kırmızı takım turu tamamlandı (K-068) ve bant-konvansiyonu kararı verildi (K-067); kalan tek kapı, kaynakçada katsayıya dayanan `[DOĞRULANMADI]` kalemlerinin kapanmasıdır (`12b`, İ-17). Bunlar kapanınca **v1.0** aynı DOI ailesinde yayımlanır. Erken yayının gerekçesi: bu arşivin bütünlük iddiası gizli kusursuzluk değil, **sınırların açık ilanıdır** — sınırlar `08-10-sentez.md` §6'da, kararların tamamı karar defterindedir. Çalışma boyunca yapılan hatalar da orada kayıtlıdır: bulunan hata sayısı, bulunmamış hata olmadığının kanıtı değildir; bağımsız denetim turları bunun için yapılır (son: `12c`, 2026-08-26 — yeniden üretim GEÇTİ).

## Bu sonucu ne çürütür

Kayıtlı yanlışlayıcılar (`08-10-sentez.md` §5): bir paralellikte gerçek **ortak hata** bulunması H3'ü diriltir ve `03/05/11`'i −0.80'e iter · Q 19:1-63'ün **640 öncesi** bir yazmada bulunması Dye'ın Q19 argümanını düşürür · klasik tefsirde **modern bilgiyle örtüşen ve dönemde karşılığı olmayan** bir anlam kilidi 09'u tersine çevirir · sansürsüz özel epigrafide vulgatadan **anlam düzeyinde** ayrılan tekrarlanan okuma `01`'i düşürür · ön-kayıtlı sayısal testin kontrol korpusunda çıkmayan bir yapı `04 sayısal`'ı 0.00'dan çıkarır.

## Yöntem araçları (sonuçtan bağımsız katkı)

Arşiv, başka tartışmalı köken iddialarına da uygulanabilir altı araç üretti: **anlam kilidi protokolü** (metin → modern-öncesi sözlük → ≥3 klasik müfessir → kilit ilanı → ancak sonra modern karşılaştırma) · **ön-kayıt + kontrol korpusu** · **"yokluk ne zaman kanıttır?" ölçütü** · **"dönemin okuru fark eder miydi?" testi** (Iulius Africanus örneğiyle ampirik meşruiyet) · **"dönemin ortak yanlışı" kategorisi** (paylaşılan yanlış inanç insanî üretim lehine pozitif kanıttır) · **kalibrasyon terimi ≠ kalem** ayrımı. Ayrıntı: `08-10-sentez.md` §7 ve `00-yontem-el-kitabi.md`.

---

## Yazar, katkı, atıf

Metinlerde geçen **"Faik"**, proje yürütücüsünün **çalışma adıdır**. Çalışma, yürütücü ile büyük dil modeli oturumları (Claude, Anthropic) arasında karar defteri disipliniyle ortak yürütülmüştür: **yorum ve ağırlıklandırmada nihai söz yürütücünün**, araştırma/tarama/hesap uygulaması modelin; her kararın kimden çıktığı `12-arsiv-karar-kaydi.md`'de kayıtlıdır.

Hata bildirimi ve karşı-kanıt katkısı özellikle davetlidir — bu arşivin türü gereği en değerli katkı, **kayıtlı yanlışlayıcılardan birini tetikleyen bulgudur**. GitHub Issues üzerinden açınız.

**Atıf:** `CITATION.cff` dosyasına bakınız (DOI, ilk Zenodo sürümüyle eklenecektir).

**Lisans:** dokümanlar (`dokumanlar/`, `sonuclar/`, `index.html`, kök `.md` dosyaları) **CC BY 4.0**; betikler (`betikler/`) **MIT**. Ayrıntı: `LICENSE.md`.

---

## English abstract

**The Qur'an Analysis Open Research Archive** (v0.9, in Turkish) is a pre-registered, decision-logged and independently audited Bayesian weighing of six evidence clusters bearing on the origins of the Qur'an — textual transmission history, linguistic structure, numerical structure, content parallels with Late Antique literature, biographical feasibility, and "scientific" themes — against six explanation models, from single-author fabrication (H1) to transcendent source (H6). Thirty-four graded evidence items are aggregated under four rules reported as a range with no privileged point estimate: **log₁₀ likelihood ratio L ∈ [−1.300, −0.775]**, i.e. the examined historical evidence strains a natural explanation (oral synthesis from the Late Antique milieu + extraordinary compositional capability + sincere subjective experience, H2+H5) roughly **6–18× less** than the transcendent-source model; the break-even prior for H6 is **85.6–95.2%**. The sign survives all four rules, Monte Carlo noise (worst-case flip probability ≈1.8%), and all but one cluster's adversarial coefficients — the primary registered fragility. Equally central results: the data adjudicate **among the natural models** — direct textual dependency on the Bible (H3) and radical late-redaction models are effectively eliminated *by this study's own sweeps* (zero shared errors in four searches; a single early written archetype), while H6 is not eliminated but no discriminating prediction for it was found (all eight "scientific miracle" claims fail a six-step semantic-lock protocol). The archive declares its falsifiers, logs all 94 decisions with rationales, marks its own limits (including ~25 load-bearing citations still awaiting verification), and reproduces its headline numbers from a single dependency-free script: `cd betikler && python3 sentez_hesap.py`. **It does not measure the existence of God; the metaphysical question closes with the reader's prior, not with this data.**
