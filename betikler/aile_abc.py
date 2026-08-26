# -*- coding: utf-8 -*-
"""Aile A, B, C - on-kayit v1.0"""
import pickle, random, json
from collections import Counter
from math import comb

random.seed(19)   # tekrarlanabilirlik
C = pickle.load(open('corpora.pkl','rb'))
S = [7,12,19,40,70,99,114,144,153,313,318,365,666,786,1000]
TOPN = 500
OUT = {}

print("="*74); print("AILE A - 'anlamli sayi' isabetleri (ilk 500 kelime bicimi)"); print("="*74)
for name, verses in C.items():
    freq = Counter(w for _,_,t in verses for w in t.split())
    top = freq.most_common(TOPN)
    counts = [c for _,c in top]
    lo, hi = min(counts), max(counts)
    Sin = [s for s in S if lo <= s <= hi]
    hits = [(w,c) for w,c in top if c in S]
    # BOS MODEL: ayni buyuklukte, ayni araliktan rastgele "anlamli sayi" kumeleri
    null = []
    for _ in range(10000):
        Srand = random.sample(range(lo, hi+1), len(Sin))
        null.append(sum(1 for _,c in top if c in Srand))
    mean = sum(null)/len(null)
    p = sum(1 for x in null if x >= len(hits))/len(null)
    print(f"\n{name}: frekans araligi {lo}-{hi} | araliktaki S elemani: {len(Sin)}")
    print(f"  GOZLENEN isabet: {len(hits)}   |  BOS MODEL ortalamasi: {mean:.2f}   |  p = {p:.4f}")
    print(f"  isabetler: {[(w,c) for w,c in hits][:8]}")
    OUT[name] = {'A': {'hits': len(hits), 'null_mean': mean, 'p': p,
                       'range': [lo,hi], 'S_in_range': len(Sin),
                       'examples': [[w,c] for w,c in hits[:10]]}}

print("\n"+"="*74); print("AILE B - birebir esit frekansli kelime ciftleri"); print("="*74)
for name, verses in C.items():
    freq = Counter(w for _,_,t in verses for w in t.split())
    top = freq.most_common(TOPN)
    byc = Counter(c for _,c in top)
    pairs = sum(comb(n,2) for n in byc.values() if n>=2)
    has_partner = sum(n for n in byc.values() if n>=2)
    print(f"\n{name}: ilk {TOPN} bicim icinde")
    print(f"  birebir esit frekansli CIFT sayisi : {pairs:,}")
    print(f"  en az bir 'esi' olan bicim sayisi  : {has_partner} / {TOPN}  (%{100*has_partner/TOPN:.1f})")
    big = sorted([(c,n) for c,n in byc.items() if n>=4], reverse=True)[:3]
    print(f"  ornek: frekans {big[0][0]} olan {big[0][1]} ayri kelime" if big else "")
    OUT[name]['B'] = {'pairs': pairs, 'has_partner': has_partner, 'topn': TOPN,
                      'pct': 100*has_partner/TOPN}

print("\n"+"="*74); print("AILE C - 19'a ve 7'ye bolunebilirlik (12 toplulastirma)"); print("="*74)
for name, verses in C.items():
    chapters = {}
    for ch, v, t in verses:
        chapters.setdefault(ch, []).append(t)
    nch = len(chapters)
    tot_v = len(verses)
    tot_w = sum(len(t.split()) for _,_,t in verses)
    tot_l = sum(len(t.replace(' ','')) for _,_,t in verses)
    aggs = {
        'toplam ayet': tot_v, 'toplam kelime': tot_w, 'toplam harf': tot_l,
        'bolum sayisi': nch,
        'bolum no toplami': sum(range(1,nch+1)),
        'bolum basina ayet toplami': sum(len(v) for v in chapters.values()),
        'bolum no + ayet sayisi toplami': sum(i+len(v) for i,v in enumerate(chapters.values(),1)),
        'ilk bolum kelime': len(' '.join(list(chapters.values())[0]).split()),
        'son bolum kelime': len(' '.join(list(chapters.values())[-1]).split()),
        'ort ayet uzunlugu (yuvarlak)': round(tot_w/tot_v),
        'benzersiz kelime bicimi': len(set(w for _,_,t in verses for w in t.split())),
        'ayet+bolum toplami': tot_v + nch,
    }
    d19 = [k for k,v in aggs.items() if v % 19 == 0]
    d7  = [k for k,v in aggs.items() if v % 7 == 0]
    print(f"\n{name}: 12 toplulastirma")
    print(f"  19'a bolunen: {len(d19)}/12 (beklenen 0.63)  {d19}")
    print(f"  7'ye bolunen : {len(d7)}/12 (beklenen 1.71)  {d7}")
    OUT[name]['C'] = {'n':12, 'div19':len(d19), 'div7':len(d7),
                      'exp19':12/19, 'exp7':12/7,
                      'which19':d19, 'which7':d7, 'aggs':aggs}

json.dump(OUT, open('sonuc_abc.json','w'), ensure_ascii=False, indent=1)
print("\n[sonuc_abc.json yazildi]")
