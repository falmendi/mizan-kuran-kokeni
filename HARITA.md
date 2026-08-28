---
title: "HARİTA — Arşiv Dizin Notu"
proje: kuran-analizi
bolum: "00"
tur: harita
durum: hazir
tags: [kuran-analizi, harita]
aliases: ["MOC", "dizin", "içindekiler"]
frontmatter-karari: K-063
---

# HARİTA — nereden başlamalı, ne nerede

Bu not arşivin dizinidir; bağlantılar standart göreli yollardır ve hem GitHub'da hem Obsidian'da çalışır. **Obsidian ipucu:** vault kökü olarak bu HARİTA'nın bulunduğu klasörü açın (kökü ve `yayin/`i AYNI vault'ta açmayın — çift kopya çakışır). Dosya bazlı yayına-hazırlık bayrakları `DURUM.md`'dedir (yayın kökünde); her dokümanın kendi `durum` alanı o bayrağın aynasıdır.

## Başlangıç yolu (üç adım)

1. [08/10 · Sentez — nihai hesap, model hükümleri, sınırlar, yanlışlayıcılar](dokumanlar/08-10-sentez.md)
2. [08-ÖN · Model durumu — tam kalem tablosu ve dört duyarlılık testi](dokumanlar/08-ON-model-durumu.md)
3. [12 · Arşiv karar kaydı — K-001'den K-107'ye bütün kararlar + açık iş listesi](dokumanlar/12-arsiv-karar-kaydi.md)

**Web kapısı:** yayın kökündeki `index.html` — **Mizan portalı**, arşivin tek web görünümü (16 sayfa; K-074/K-075; GitHub Pages girişi). Tek belgelik metin anlatımı: [Okur sürümü](dokumanlar/13-okur-surumu.md)

## 00 · Sözleşme ve yöntem

- [Çekirdek instruction — çalışma sözleşmesi, H1-H6, sekiz kural](dokumanlar/00-cekirdek-instruction.md)
- [Yöntem el kitabı — modellerin beklediği/beklemediği, işleyen kurallar](dokumanlar/00-yontem-el-kitabi.md)

## 01 · Metin aktarım tarihi

- [Ham veri ve metin tarihi — küme envanteri](dokumanlar/01-ham-veri-metin-tarihi.md)
- [Grafiti verisi (Imbert) — veri dosyası](dokumanlar/01b-grafiti-verisi-imbert.md)
- [Imbert 2000 okuma notu](dokumanlar/01c-imbert-2000-kuran-grafiti.md)
- [Little 2025 okuma notu (ʿUthmân kanonlaşması)](dokumanlar/01d-little-2025.md)

## 03/05/11 · İçerik paralelliği

- [Ana envanter — paralellik tablosu, kova sistemi, küme hesabı](dokumanlar/03-05-11-icerik-paralelligi.md)
- Birincil kaynak okumaları: [Dye (Le Coran des historiens)](dokumanlar/03-05-11-EK-dye-birincil.md) · [Dye 2023 "The Qur'anic Mary"](dokumanlar/03-05-11-EK2-dye-2023.md) · [Goudarzi "Worship"](dokumanlar/03-05-11-EK3-goudarzi-worship.md) · [Zellentin 2025](dokumanlar/03-05-11-EK4-zellentin-2025.md) · [Dye LCDH böl. 18](dokumanlar/03-05-11-EK5-dye-lcdh18.md)
- [Almanca/Fransızca literatür taraması](dokumanlar/03b-almanca-fransizca-tarama.md)
- [Kırmızı takım turu (03)](dokumanlar/03c-kirmizi-takim.md)

## 04 · Dilsel ve sayısal yapı

- [Sayısal ön-kayıt — **değiştirilemez; frontmatter'dan da muaf (K-063)**](dokumanlar/04-sayisal-on-kayit.md)
- [Dilsel yapı](dokumanlar/04b-dilsel-yapi.md)
- [Sayısal betikler ve sonuçlar](dokumanlar/04c-sayisal-betikler.md)

## 06/07 · Biyografik imkânlar

- [Biyografik imkânlar ve insanî üretim modelleri](dokumanlar/06-07-biyografik-imkanlar.md)

## 09 · Bilimsel temalar

- [Bilimsel temalar ve embriyoloji — anlam kilidi protokolü uygulamaları](dokumanlar/09-bilimsel-temalar-embriyoloji.md)

## 11 · Simetri kontrolleri (Tanah / Yeni Ahit)

- [Simetri kontrolü sentezi — kapanış hükümleri](dokumanlar/11-simetri-kontrolu-sentez.md)
- Ham envanterler (kırmızı takım K-068'de geçti): [Tanah simetri kontrolü (EK)](dokumanlar/11-EK-tanah-simetri-kontrolu.md) · [Tanah karşı-yön ayetler](dokumanlar/11b-tanah-karsi-yon-ayetler.md) · [Yeni Ahit simetrisi](dokumanlar/11c-yeni-ahit-simetri.md)
- [Dönem taraması](dokumanlar/11d-donem-taramasi.md)
- [Tesei / Kathisma düzeltme kaydı](dokumanlar/11e-tesei-kathisma.md)

## 12 · Kararlar, kaynakça, denetim

- [Arşiv karar kaydı · 110 karar, gerekçeleriyle](dokumanlar/12-arsiv-karar-kaydi.md)
- [Kaynakça + `[DOĞRULANMADI]` listesi](dokumanlar/12b-kaynakca-ve-dogrulanmamis-kaynaklar.md)
- [**Okuma kaydı** · ne okundu, nereye kadar, nasıl erişildi](dokumanlar/12d-okuma-kaydi.md)
- [Bağımsız denetim raporu (2026-08-26)](dokumanlar/12c-bagimsiz-denetim-2026-08-26.md)

## Betikler ve çıktılar

- Kanonik kalem tablosu: [betikler/kalemler.py](betikler/kalemler.py) — **tek doğruluk kaynağı** (K-020); markdown tabloları ondan türetilir
- Nihai hesap: [betikler/sentez_hesap.py](betikler/sentez_hesap.py) — `cd betikler && python3 sentez_hesap.py`
- Web görünümü: kökteki [index.html](index.html) — Mizan portalı. *(Eski ayrı rapor sayfaları K-075'te emekliye ayrıldı; içerikleri portalın 4, 5 ve 10. bölümlerinin derin katmanına taşındı.)*
- Donmuş sayısal çıktılar: `sonuclar/` (4 JSON)
