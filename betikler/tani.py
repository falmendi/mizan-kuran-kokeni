import pickle, random
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))
W = "יהוה אלהימ משה אברהמ יצחק יעקב דוד שלמה ישראל תורה מלכ כהנ נביא ציונ ירושלמ שבת ברית חכמה מלאכ שמימ".split()
DMIN,DMAX=2,50
def els(t,ws):
    tot=0; rv=[w[::-1] for w in ws]
    for d in range(DMIN,DMAX+1):
        for i in range(d):
            s=t[i::d]
            if len(s)<3: continue
            for w in ws: tot+=s.count(w)
            for w in rv: tot+=s.count(w)
    return tot
ws_all=[w for _,_,t in C['Tanah'] for w in t.split()]
for lab, sub in [('3 harfli kelimeler', [w for w in W if len(w)==3]),
                 ('4+ harfli kelimeler', [w for w in W if len(w)>=4])]:
    if not sub: continue
    text=''.join(ws_all); obs=els(text,sub); pool=list(ws_all); null=[]
    for _ in range(20):
        random.shuffle(pool); null.append(els(''.join(pool),sub))
    m=sum(null)/len(null); sd=(sum((x-m)**2 for x in null)/len(null))**.5
    print(f"{lab:<22} ({len(sub)} kelime): gercek={obs:>8,}  bos={m:>9,.0f}  z={(obs-m)/sd:+.2f}")
