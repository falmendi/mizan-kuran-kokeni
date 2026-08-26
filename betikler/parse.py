# -*- coding: utf-8 -*-
"""04-A deneyi: uc kulliyati on-kayittaki normalizasyona gore ayristirir."""
import json, re, os, unicodedata, pickle

# ---------- ARAPCA ----------
AR_DIAC = re.compile(r'[ً-ْٰـۖ-ࣰۭ-ࣿٓ-ٕٖ-ٟ]')
def norm_ar(s):
    s = AR_DIAC.sub('', s)
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا')
    s = s.replace('ى','ي')
    s = re.sub(r'[^ء-ي\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def load_quran():
    d = json.load(open('t_quran.json', encoding='utf-8'))
    verses = []
    for ch in range(1, 115):
        for v in d[str(ch)]:
            verses.append((ch, v['verse'], norm_ar(v['text'])))
    return verses

# ---------- IBRANICE ----------
HE_DIAC = re.compile(r'[֑-ׇ]')
FINALS = {'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}
def norm_he(s):
    s = HE_DIAC.sub('', s)
    s = s.replace('/', '')          # morfem ayiricisi kaldirilir (kelime = tam bicim)
    s = s.replace('־', ' ')    # maqqef = kelime ayirici
    s = ''.join(FINALS.get(c, c) for c in s)
    s = re.sub(r'[^א-ת\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

BOOKS = "Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal".split()
def load_tanakh():
    verses = []
    vre = re.compile(r'<verse osisID="([^"]+)">(.*?)</verse>', re.S)
    wre = re.compile(r'<w[^>]*>(.*?)</w>', re.S)
    for bi, b in enumerate(BOOKS, 1):
        x = open(f'wlc/{b}.xml', encoding='utf-8').read()
        for osis, body in vre.findall(x):
            words = [norm_he(w) for w in wre.findall(body)]
            txt = ' '.join(w for w in words if w)
            parts = osis.split('.')
            verses.append((bi, f"{parts[1]}.{parts[2]}" if len(parts) > 2 else osis, txt))
    return verses

# ---------- YUNANCA ----------
def norm_gr(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace('ς', 'σ')
    s = re.sub(r'[^α-ω\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def load_nt():
    verses, cur, buf = [], None, []
    with open('nestle-mat.txt', encoding='utf-8-sig') as f:
        next(f)
        for line in f:
            p = line.rstrip('\n').split('\t')
            if len(p) < 2: continue
            bcv, tok = p[0], norm_gr(p[1])
            if bcv != cur:
                if cur: verses.append((cur.split()[0], cur, ' '.join(buf)))
                cur, buf = bcv, []
            if tok: buf.append(tok)
    if cur: verses.append((cur.split()[0], cur, ' '.join(buf)))
    return verses

if __name__ == '__main__':
    C = {'Kuran': load_quran(), 'Tanah': load_tanakh(), 'YeniAhit': load_nt()}
    for k, v in C.items():
        w = sum(len(t.split()) for _, _, t in v)
        L = sum(len(t.replace(' ', '')) for _, _, t in v)
        print(f'{k:<9} ayet={len(v):>6}  kelime={w:>7}  harf={L:>8}')
        print(f'          ornek: {v[0][2][:70]}')
    pickle.dump(C, open('corpora.pkl','wb'))
