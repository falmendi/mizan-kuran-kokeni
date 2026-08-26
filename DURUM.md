# DURUM MANİFESTİ — v0.9 (2026-08-26)

Bu arşiv **durum bayraklı erken yayındır** (karar K-062). Her dosyanın yayına-hazırlık durumu aşağıdadır. Dokümanlar (ön-kayıt dosyası hariç) K-063 gereği YAML frontmatter taşır; her dosyanın `durum` alanı **bu manifestin aynasıdır, çelişkide bu manifest esastır**. Dizin notu: `HARITA.md`. Bayraklar:

- ✅ **HAZIR** — içerik güncel, K-061 sayılarıyla tutarlı, bilinen bayatlık yok.
- 🟥 **KIRMIZI-TAKIM-BEKLİYOR** — içerik çalışır durumda ama düşmanca okuma turundan (kırmızı takım) geçmedi; yayına-hazır SAYILMAZ, ham çalışma dosyası olarak okuyunuz (İ-08).
- 📊 **TÜRETİLMİŞ** — kanonik kaynaktan üretilmiş görünüm/çıktı; çelişkide kanonik kaynak esastır.

**Arşiv-geneli sınırlar** (dosya bayrağından bağımsız, `08-10-sentez.md` §6'daki "dürüst liste"): katsayılar duyarlılık parametresidir; 26 kalemin bandı post-hoc ilan edilmiştir (K-011); kaynakçada katsayıya dayanan **34 tam + 1 kısmen `[DOĞRULANMADI]`** kalemi açıktır (İ-17); bir bant-konvansiyonu gerilimi (İ-64) karara bağlanmayı beklemektedir; toplama kuralları olasılık teorisinden türetilmiş değildir (bu yüzden dördü birden raporlanır).

## dokumanlar/ (31)

| Dosya | Durum | Not |
|---|---|---|
| `00-cekirdek-instruction.md` | ✅ | Çalışma sözleşmesi (v1.0) |
| `00-yontem-el-kitabi.md` | ✅ | v1.0 + "işleyen kurallar" EK işaretçisi; v1.1 kararı açık |
| `01-ham-veri-metin-tarihi.md` | ✅ | K-050/K-061 güncel |
| `01b-grafiti-verisi-imbert.md` | ✅ | Veri dosyası |
| `01c-imbert-2000-kuran-grafiti.md` | ✅ | Birincil kaynak okuması |
| `01d-little-2025.md` | ✅ | Birincil kaynak okuması (K-050) |
| `03-05-11-icerik-paralelligi.md` | ✅ | Ana envanter; 12c/K-061 düzeltmeleri işli |
| `03-05-11-EK-dye-birincil.md` | ✅ | Birincil kaynak okuması |
| `03-05-11-EK2-dye-2023.md` | ✅ | Birincil kaynak okuması (K-047) |
| `03-05-11-EK3-goudarzi-worship.md` | ✅ | Birincil kaynak okuması (K-051) |
| `03-05-11-EK4-zellentin-2025.md` | ✅ | Birincil kaynak okuması (K-054) |
| `03-05-11-EK5-dye-lcdh18.md` | ✅ | Birincil kaynak okuması (K-055) |
| `03b-almanca-fransizca-tarama.md` | ✅ | Tarama kaydı |
| `03c-kirmizi-takim.md` | ✅ | `03` kümesinin kırmızı takım turu |
| `04-sayisal-on-kayit.md` | ✅ | **ÖN-KAYIT — değiştirilemez** |
| `04b-dilsel-yapi.md` | ✅ | |
| `04c-sayisal-betikler.md` | ✅ | ⚠ gömülü kod kopyaları güncellenmez; kanonik olan `betikler/` (K-020) |
| `06-07-biyografik-imkanlar.md` | ✅ | §G "tarihsel ara durum" işaretli |
| `08-ON-model-durumu.md` | ✅ | Tam kalem tablosu; tek devir noktası (rev. 3, K-061) |
| `08-10-sentez.md` | ✅ | Nihai sentez (rev. 3, K-061) |
| `09-bilimsel-temalar-embriyoloji.md` | ✅ | §6 kanonik-bant dipnotlu |
| `11-simetri-kontrolu-sentez.md` | ✅ | Simetri sentezi (kapanış hükümleri burada) |
| `11-EK-tanah-simetri-kontrolu.md` | 🟥 | Kırmızı takım geçişi bekliyor (İ-08) |
| `11b-tanah-karsi-yon-ayetler.md` | 🟥 | Kırmızı takım geçişi bekliyor (İ-08) |
| `11c-yeni-ahit-simetri.md` | 🟥 | Kırmızı takım geçişi bekliyor (İ-08) |
| `11d-donem-taramasi.md` | ✅ | |
| `11e-tesei-kathisma.md` | ✅ | Tesei 2025 düzeltme kaydı |
| `12-arsiv-karar-kaydi.md` | ✅ | **64 karar + açık iş listesi — arşivin omurgası** |
| `13-olasilik-analizi-v2.md` | 🟥 | Okur sürümü: v1'in (GPT diyaloğu) arşiv temelli yeniden yazımı + denetimi (K-064); kırmızı takım turu görmedi (İ-08) |
| `12b-kaynakca-ve-dogrulanmamis-kaynaklar.md` | ✅ | Konsolide kaynakça; `[DOĞRULANMADI]` sayımı açıkça işli |
| `12c-bagimsiz-denetim-2026-08-26.md` | ✅ | Bağımsız denetim raporu + uygulama kaydı |

## betikler/ (22)

| Grup | Dosyalar | Durum |
|---|---|---|
| **Kanonik tablo** | `kalemler.py` | ✅ **Tek doğruluk kaynağı** (K-020); K-061 bant konvansiyonu başlıkta |
| Çekirdek protokol | `bayes_protokol.py` · `bayes_protokol_test.py` | ✅ `grup_L` (K-061) · `b_yildiz` (K-021) |
| Hesap (korpussuz koşar) | `sentez_hesap.py` · `model_durumu.py` · `kural_karsilastirma.py` · `uzlastirma_03.py` · `tani_i19.py` | ✅ hepsi `kalemler.py`'yi import eder, kopya tutmaz |
| Korpus gerektirir | `parse.py` · `aile_abc.py` · `aile_a_duzeltme.py` · `aile_d.py` · `aile_d3.py` · `stilo.py` · `stilo2.py` · `stilo3.py` · `stres.py` · `surum.py` · `norm_test.py` · `ek.py` · `ek2.py` · `tani.py` | ✅ `corpora.pkl` README'deki kamu kaynaklarından yeniden kurulur |

## raporlar/ ve sonuclar/

| Dosya | Durum | Not |
|---|---|---|
| `raporlar/sentez-raporu.html` | 📊 | K-061 sayılarıyla; kanonik = `kalemler.py` + `08-10-sentez.md` |
| `raporlar/okur-surumu-v2.html` · depo kökünde `index.html` | 📊 | 13'ün web görünümü (K-065; GitHub Pages girişi) — kaynak 13 🟥 olduğu sürece bu da 🟥 sayılır |
| `raporlar/sayisal-yapi-raporu.html` | 📊 | 04 sayısal blok görünümü |
| `sonuclar/*.json` (4) | 📊 | Sayısal aile betiklerinin donmuş çıktıları |

## Bu yayında OLMAYANLAR

- `temin/` — telif korumalı kaynak PDF'leri. Künyeleri ve doğrulama durumları `12b`'dedir; yayımlanamazlar.
- Oturum-operasyon dosyaları (devir notu, senkronizasyon notu, yayın kılavuzu) — araştırma içeriği değildir.
- `corpora.pkl` (939 MB türetilmiş korpus) — README'deki kamu kaynaklarından `parse.py` ile yeniden kurulur.

## v1.0 kapısı

v1.0 şunlar kapanınca çıkar: 🟥 dosyaların (11-EK · 11b · 11c · 13) kırmızı takım geçişi (İ-08) · katsayıya dayanan `[DOĞRULANMADI]` kalemlerinin doğrulanması ya da ilgili kalemlerin düşürülmesi (İ-17) · İ-64 bant-konvansiyonu kararı. Sürüm geçmişi Zenodo DOI ailesinde tutulur.
