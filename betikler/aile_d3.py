import pickle, random, json, time
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))
WORDS = {
 'Tanah': "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split(),
 'YeniAhit': "ιησουσ χριστοσ θεοσ κυριοσ πνευμα πετροσ παυλοσ μαρια ιωαννησ αγγελοσ βασιλεια σωτηρ αποστολοσ εκκλησια σταυροσ αναστασισ ευαγγελιον αμαρτια δικαιοσυνη αγαπη".split(),
}
DMIN,DMAX = 2,50
def els(text, words):
    tot=0; rev=[w[::-1] for w in words]
    for d in range(DMIN,DMAX+1):
        for i in range(d):
            s=text[i::d]
            if len(s)<3: continue
            for w in words: tot+=s.count(w)
            for w in rev:   tot+=s.count(w)
    return tot
OUT={}
# 1) Yunanca - harf duzeyi karistirma
name='YeniAhit'; verses=C[name]
text=''.join(t.replace(' ','') for _,_,t in verses); words=WORDS[name]
obs=els(text,words); ch=list(text); null=[]
for _ in range(30):
    random.shuffle(ch); null.append(els(''.join(ch),words))
m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
p=(sum(1 for x in null if x>=obs)+1)/31
print(f"{name}: harf={len(text):,}  gercek={obs:,}  karistirilmis={m:,.0f} (sd {sd:,.0f})  z={(obs-m)/sd:+.2f}  p={p:.4f}")
OUT[name]={'obs':obs,'null_mean':m,'null_sd':sd,'z':(obs-m)/sd,'p':p,'null_type':'harf'}

# 2) Ibranice - KELIME duzeyi karistirma (harf-ici yapiyi korur; daha muhafazakar bos model)
name='Tanah'; verses=C[name]
ws=[w for _,_,t in verses for w in t.split()]
text=''.join(ws); words=WORDS[name]
obs=els(text,words); null=[]
for _ in range(30):
    random.shuffle(ws); null.append(els(''.join(ws),words))
m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
p=(sum(1 for x in null if x>=obs)+1)/31
print(f"{name} (KELIME duzeyi karistirma): gercek={obs:,}  karistirilmis={m:,.0f} (sd {sd:,.0f})  z={(obs-m)/sd:+.2f}  p={p:.4f}")
OUT['Tanah_kelime']={'obs':obs,'null_mean':m,'null_sd':sd,'z':(obs-m)/sd,'p':p,'null_type':'kelime'}
json.dump(OUT, open('sonuc_d3.json','w'), ensure_ascii=False, indent=1)
