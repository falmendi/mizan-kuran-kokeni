# -*- coding: utf-8 -*-
"""AILE A - DUZELTILMIS BOS MODEL.
Sorun: S kumesi kucuk sayi agirlikli; frekans dagilimi da (Zipf) kucuk sayilarda yigiliyor.
Duzduzgun araliktan cekilen rastgele kume haksiz bir karsilastirma yapiyordu.
Duzeltme: BUYUKLUK-ESLESTIRILMIS bos model - her s icin s'nin +-%20 penceresinden rastgele sayi.
Soru artik dogru: '365' ozel mi, yoksa 358 veya 371 de ayni isi gorur mu?
"""
import pickle, random, json
from collections import Counter
random.seed(19)
C = pickle.load(open('corpora.pkl','rb'))
S = [7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]
TOPN, NSIM = 500, 20000
OUT = {}
print("="*74); print("AILE A - DUZELTILMIS (buyukluk-eslestirilmis bos model)"); print("="*74)
for name, verses in C.items():
    freq = Counter(w for _,_,t in verses for w in t.split())
    top = freq.most_common(TOPN)
    cset = Counter(c for _,c in top)
    lo, hi = min(cset), max(cset)
    Sin = [s for s in S if lo <= s <= hi]
    obs = sum(cset[s] for s in Sin)
    null = []
    for _ in range(NSIM):
        tot = 0
        for s in Sin:
            w = max(1, int(s*0.2))
            cand = [x for x in range(max(lo, s-w), min(hi, s+w)+1) if x != s]
            tot += cset[random.choice(cand)] if cand else 0
        null.append(tot)
    mean = sum(null)/len(null)
    p = (sum(1 for x in null if x >= obs)+1)/(NSIM+1)
    print(f"\n{name}: aralik {lo}-{hi} | test edilen S elemani: {len(Sin)}")
    print(f"  GOZLENEN : {obs}")
    print(f"  BOS MODEL: ortalama {mean:.2f}  (buyukluk-eslestirilmis komsu sayilar)")
    print(f"  p = {p:.4f}   {'-> ANLAMLI DEGIL' if p>0.05 else '-> ham p<0.05, Bonferroni sonrasi bakilacak'}")
    OUT[name] = {'obs':obs,'null_mean':mean,'p_raw':p,'S_in':len(Sin),'range':[lo,hi]}
print("\n" + "-"*74)
print("Bonferroni: 3 metin x 4 aile = 12 test -> esik 0.05/12 = 0.0042")
for k,v in OUT.items():
    print(f"  {k:<9} ham p={v['p_raw']:.4f}  duzeltilmis p={min(1,v['p_raw']*12):.4f}  "
          f"{'ANLAMLI DEGIL' if v['p_raw']*12>0.05 else 'ANLAMLI'}")
json.dump(OUT, open('sonuc_a_duzeltilmis.json','w'), ensure_ascii=False, indent=1)

print("\n" + "="*74); print("AILE C - BAGIMLILIK DENETIMI"); print("="*74)
print("Kuran'in 19'a bolunen iki toplulastirmasi BAGIMSIZ DEGIL:")
print("  bolum sayisi        = 114 = 19 x 6")
print("  bolum no toplami    = 1+2+...+114 = 114x115/2 = 6555 = 19 x 345")
print("  -> Ikincisi birincinin MATEMATIKSEL SONUCU: 114=19k ise toplam da 19'un katidir.")
print("  -> Gercek bagimsiz isabet: 2 degil, 1/12. Beklenen 0.63. Fark yok.")
