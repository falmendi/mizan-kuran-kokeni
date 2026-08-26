# -*- coding: utf-8 -*-
"""AILE D - Esit aralikli harf dizileri (ELS / 'Bible Code'). McKay yontemi.
Bos model: ayni metnin HARF DUZEYINDE karistirilmis kopyalari."""
import pickle, random, json, time
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))

# --- KELIME LISTELERI: sonuclardan once sabitlendi (on-kayit s.5, Aile D) ---
WORDS = {
 'Kuran': "الله رحمن رحيم قران محمد ابراهيم موسي عيسي مريم ادم نوح يوسف داود سليمان جنة نار ملك شيطان كتاب رسول".split(),
 'Tanah': "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split(),
 'YeniAhit': "ιησουσ χριστοσ θεοσ κυριοσ πνευμα πετροσ παυλοσ μαρια ιωαννησ αγγελοσ βασιλεια σωτηρ αποστολοσ εκκλησια σταυροσ αναστασισ ευαγγελιον αμαρτια δικαιοσυνη αγαπη".split(),
}
DMIN, DMAX, NSHUF = 2, 50, 30

def els_hits(text, words):
    tot = 0
    rev = [w[::-1] for w in words]
    for d in range(DMIN, DMAX+1):
        for i in range(d):
            s = text[i::d]
            if len(s) < 3: continue
            for w in words: tot += s.count(w)
            for w in rev:   tot += s.count(w)
    return tot

OUT = {}
for name, verses in [(k,v) for k,v in C.items() if k!='Kuran']:
    text = ''.join(t.replace(' ','') for _,_,t in verses)
    words = [w for w in WORDS[name] if 3 <= len(w) <= 8]
    t0 = time.time()
    obs = els_hits(text, words)
    per = time.time()-t0
    chars = list(text)
    null = []
    for k in range(NSHUF):
        random.shuffle(chars)
        null.append(els_hits(''.join(chars), words))
    mean = sum(null)/len(null)
    sd = (sum((x-mean)**2 for x in null)/len(null))**0.5
    ge = sum(1 for x in null if x >= obs)
    p = (ge+1)/(NSHUF+1)
    z = (obs-mean)/sd if sd else 0
    print(f"\n{name}: harf={len(text):,} | {len(words)} kelime | d=2..50 | {NSHUF} permutasyon ({per:.1f}s/gecis)")
    print(f"  GERCEK metin ELS isabeti : {obs:,}")
    print(f"  KARISTIRILMIS ortalama   : {mean:,.0f}  (sd {sd:,.0f})")
    print(f"  z = {z:+.2f}   p = {p:.4f}   {'-> AYIRT EDILEMEZ' if p>0.05 else '-> FARK VAR'}")
    OUT[name] = {'obs':obs,'null_mean':mean,'null_sd':sd,'z':z,'p':p,
                 'chars':len(text),'nwords':len(words),'nshuf':NSHUF}
json.dump(OUT, open('sonuc_d2.json','w'), ensure_ascii=False, indent=1)
print("\n[sonuc_d.json yazildi]")
