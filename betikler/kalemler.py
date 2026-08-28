# -*- coding: utf-8 -*-
"""KANONİK KALEM TABLOSU — Kur'an Analizi.

TEK DOĞRULUK KAYNAĞI. Bütün hesap betikleri bunu import eder; kimse
kendi kopyasını tutmaz. (K-020: iki ayrı kopya tutulduğu için model
üç farklı sürümde dolaşıyordu.)

Kalem biçimi: (ad, L, (bant_alt, bant_ust), kaynak_grubu)
Pozitif L = H6 (askin kaynak) lehine. Negatif = dogal modeller lehine.

BANT KONVANSIYONU (K-061): KAYITLI olmayan her bantin SAF MEKANIK L±h
oldugu ilan edildi (h = derece yarim genisligi: S ±0.10, A ±0.15,
B ±0.25, C ±0.15; tavan yalniz KATSAYIYI sinirlar, bant uclarini
kirpmaz — K-028/K-047 emsali). KAYITLI uc kalem muaf: Medjedovic,
"Uygun vahiy", "86:7". Denetim D-02'nin buldugu 6 uyumsuz kalem
(Imbert ters-etki, Tur donusumu, Recasting, Paralellik kulliyati,
Azar, Stein) K-061'de mekanik banda cekildi.

Guncel: K-061 sonrasi (K-047 katsayilari + K-061 mekanik bantlar).
Blok dosyasi: 03-05-11-icerik-paralelligi.md §F.
"""

M={
"01 metin aktarimi":[
 ("C14+rasm arketip",+0.20,(0.05,0.35),"yazma"),("San'a' C-1",-0.10,(-0.20,0.0),"yazma"),
 ("Grafiti anlam varyanti 0",+0.15,(-0.10,0.40),"epigrafi"),
 ("Grafiti bicim varyantlari",-0.10,(-0.35,0.15),"epigrafi"),
 ("Imbert ters-etki",-0.05,(-0.20,0.10),"epigrafi")],
"04 dil":[
 ("van Putten Hicazi",+0.15,(0.0,0.30),"tarihsel dilbilim"),("Aramice arkaik",+0.15,(0.0,0.30),"tarihsel dilbilim"),
 ("Stilometri (kendi olcumumuz)",0.0,(0.0,0.0),"kendi olcumumuz"),("I'caz gec",0.0,(0.0,0.0),"doktrin"),
 ("Tur donusumu",-0.10,(-0.25,0.05),"tur")],
"04 sayisal":[("On-kayitli test — NULL",0.0,(0.0,0.0),"on-kayit")],
"03/05/11 icerik":[
 ("Paralellik kulliyati (kova 3)",-0.30,(-0.55,-0.05),"paralellik"),
 ("Recasting",-0.10,(-0.25,0.05),"paralellik"),
 ("Azar < Ibranice Elizer (baskin gorus) YENI",-0.10,(-0.25,0.05),"isim turetmesi"),
 ("Dye Q19 provenans+formation [Sana'a 1]",-0.15,(-0.40,0.10),"Dye"),  # K-047: I-54 birinci elden okundu (EK2), -0.20 -> -0.15; bant mekanik B -> +-0.25 (I-58 kapandi)
 ("Sinai karsi-hucumu",+0.15,(0.0,0.30),"Dye"),  # K-046: derece A (JIQSA 2024 birinci elden tam okundu, K-044/K-045), bant mekanik A -> +-0.15
 ("Gilliot informant/targum",-0.15,(-0.40,0.10),"Gilliot"),
 # K-028: "Epigrafik sessizlik + tektanricilik" IKIYE AYRILDI (Faik karari).
 # Bantlar derece kuralindan MEKANIK turetildi: A -> +-0.15, C -> +-0.15 tavan |L|<=0.15.
 # Ikisi de ayni kaynak grubunda ("epigrafi") cunku ikisi de Al-Jallad & Sidky 2026'dan.
 ("Tektanrici ortam: organik yayilim mekanizmasi belgelendi",+0.15,(0.0,0.30),"epigrafi"),
 ("Ayrintili Incili anlatinin kanali: mekanizma GOSTERILMIYOR",-0.05,(-0.20,0.10),"epigrafi"),
 ("Yazili Arapca kanal belgelenmemis",+0.10,(-0.15,0.35),"Arapca kanal"),
 ("'Hata/karisiklik' terki",0.0,(0.0,0.0),"alan")],
"06/07 biyografik":[
 ("Ummi",0.0,(0.0,0.0),"anlam kilidi"),("Okuryazarlik Stein",+0.05,(-0.10,0.20),"epigrafi"),  # K-100 (Faik): birincil metin okundu (K-099); Stein'in kendi sonucu Mekke/Medine okuryazarlarini "epeyce makul" buluyor -> +0.10 -> +0.05, bant mekanik C (+-0.15)
 ("Medjedovic sozlu kapasite",-0.35,(-0.60,-0.15),"sozlu kompozisyon"),
 ("Aleyhte pasajlar (H5'e atil)",0.0,(-0.15,0.15),"metin-ici"),
 ("Uygun vahiy",-0.25,(-0.50,-0.10),"metin-ici"),
 ("Kaynak temeli Peters",0.0,(0.0,0.0),"kaynak tenkidi"),
 ("Patolojik model elendi",+0.10,(-0.15,0.35),"tibbi")],
"09 bilimsel temalar":[
 ("Embriyoloji donemde mevcut",-0.30,(-0.45,-0.15),"donem taramasi"),
 ("Kozmoloji donemde mevcut",-0.30,(-0.45,-0.15),"donem taramasi"),
 ("Kova A=0 uc metinde de",0.0,(0.0,0.0),"anlam kilidi"),
 ("86:7 anatomik",-0.10,(-0.30,0.0),"anlam kilidi"),
 ("Bucaille/Moore [K-005]",0.0,(0.0,0.0),"apolojetik"),
 ("Katade",0.0,(0.0,0.0),"gelenek-ici")],
}
