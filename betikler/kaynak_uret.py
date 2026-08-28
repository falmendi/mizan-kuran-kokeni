# -*- coding: utf-8 -*-
"""Bolum kaynak listelerini ve K-015 uygunluk turunu URETIR (K-113).
Elle liste yazilmaz; tek dogruluk kaynagi kaynak_haritasi.py + kalemler.py."""
import sys, collections, re
sys.path.insert(0, __file__.rsplit("/",1)[0] if "/" in __file__ else ".")
from kalemler import M
from kaynak_haritasi import OKUMA, KUME_BOLUM, ACIK

KALEM_KUME = {ad: kume for kume, ks in M.items() for ad,_,_,_ in ks}
KALEM_L    = {ad: L    for kume, ks in M.items() for ad,L,_,_ in ks}

def bolumler(kalem, bolum):
    if kalem:
        kume = KALEM_KUME.get(kalem)
        if kume is None: return ["?BILINMEYEN KALEM: %s" % kalem]
        return KUME_BOLUM[kume]
    return [bolum]

def bolum_kaynaklari():
    d = collections.defaultdict(list)
    for kaynak, okunan, kalem, bolum, erisim in OKUMA:
        for b in bolumler(kalem, bolum):
            d[b].append({"kaynak":kaynak,"okunan":okunan,"kalem":kalem,"erisim":erisim})
    return d

def k015():
    """Katsayi tasiyan her kalemin arkasinda okuma var mi?"""
    okunan = collections.Counter()
    for _,_,kalem,_,_ in OKUMA:
        if kalem: okunan[kalem] += 1
    tasiyan = [(ad,L) for ad,L in KALEM_L.items() if abs(L) > 1e-9]
    aciklar  = [(ad,L) for ad,L in tasiyan if okunan[ad] == 0]
    return tasiyan, aciklar, okunan

if __name__ == "__main__":
    d = bolum_kaynaklari()
    print("### BOLUM BASINA KAYNAK\n")
    for b in sorted(d):
        print("── Bölüm %s  (%d kaynak)" % (b, len(d[b])))
        for x in sorted(d[b], key=lambda y:(y["kalem"] or "zzz", y["kaynak"])):
            print("    %-72s | %s" % (x["kaynak"][:72], (x["kalem"] or "—")[:40]))
        print()
    tasiyan, aciklar, okunan = k015()
    print("### K-015 UYGUNLUK TURU\n")
    print("  katsayi tasiyan kalem : %d" % len(tasiyan))
    print("  arkasinda okuma OLAN  : %d" % (len(tasiyan)-len(aciklar)))
    if aciklar:
        print("\n  ⚠ ARKASINDA KAYITLI OKUMA OLMAYAN KALEM: %d" % len(aciklar))
        for ad,L in sorted(aciklar, key=lambda x:-abs(x[1])):
            print("     %+0.3f  %-46s [%s]" % (L, ad, KALEM_KUME[ad]))
    else:
        print("  (temiz)")

# ---------------------------------------------------------------------------
def portal_blok(b):
    """Bir bolumun kaynak listesini portal derin-katman HTML'i olarak uretir."""
    d = bolum_kaynaklari().get(b, [])
    if not d: return None
    # kaleme gore grupla; kalemsizler sona
    g = collections.OrderedDict()
    for x in sorted(d, key=lambda y: (y["kalem"] is None, y["kalem"] or "", y["kaynak"])):
        g.setdefault(x["kalem"], []).append(x)
    CIP = {"açık erişim":"dusuk","temin":"dusuk","tenkitli baskı":"dusuk","dijital külliyat":"dusuk",
           "birincil belge":"dusuk","kütüphane taraması":"dusuk","doğrudan":"dusuk",
           "inceleme nesnesi":"dusuk","önizleme":"notr","kısmî":"notr",
           "doğrulanmadı":"acik","erişilemedi":"acik","⚠ adressiz":"acik"}
    h = ['<p>Bu bölümün sonucunu taşıyan okumalar. Her satır bir <strong>kanıt kalemine</strong> bağlı; '
         'kalemi olmayanlar bölümün bağlam okumasıdır. Liste elle yazılmıyor, '
         '<span class="mono">kaynak_haritasi.py</span>\'den üretiliyor.</p>']
    for kalem, xs in g.items():
        bas = ('Kalem: <strong>%s</strong> <span class="mono">%+0.2f</span>' % (kalem, KALEM_L.get(kalem,0.0))
               if kalem else '<strong>Bağlam okumaları</strong> <span class="terim">(tek bir kaleme bağlı değil)</span>')
        h.append('<h4 style="margin-top:22px">%s</h4>' % bas)
        h.append('<ul class="kunye">')
        for x in xs:
            h.append('<li><span class="cip %s">%s</span><div><strong>%s</strong> — %s</div></li>'
                     % (CIP.get(x["erisim"],"notr"), x["erisim"], x["kaynak"], x["okunan"]))
        h.append('</ul>')
    # ACIK kunyeler: okunmayan da gorunur olmali (El Kitabi §3)
    ac = [x for x in ACIK if x[3] == b]
    if ac:
        h.append('<h4 style="margin-top:26px">Açık künyeler <span class="terim">(bu bölümde okunmamış olanlar)</span></h4>')
        h.append('<p class="alt">Arşivin kuralı: okunamayan kaynak gizlenmez, sayısıyla birlikte yayımlanır.</p>')
        h.append('<ul class="kunye">')
        for kaynak, durum, neden, _, kalem in ac:
            ek = ' <span class="terim">— kalem: %s</span>' % kalem if kalem else ''
            h.append('<li><span class="cip acik">%s</span><div><strong>%s</strong>%s<br>%s</div></li>'
                     % (durum, kaynak, ek, neden))
        h.append('</ul>')
    ham = "\n".join(h)
    # markdown `kod` -> <code>kod</code>  (kacistan ONCE, yoksa backtick metne sizar)
    ham = re.sub(r"`([^`]+)`", r"<code>\1</code>", ham)
    # markdown vurgu -> HTML.  (K-118: portalda YILDIZLAR gorunuyordu; ekran
    # goruntusu yakaladi. K-119: ic ice vurgu da var — **Yazar, *Eser* s.**;
    # once KALIN (ici *  icerebilir), sonra EGIK. Sirasi onemli.)
    ham = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", ham)
    ham = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", ham)
    # Blok bir JS SABLON DIZESI icine giriyor: backtick ve ${ kacisla yazilmali.
    # (Ilk denemede `ashaar` kaynak adindaki backtick sablonu kirdi — node --check yakaladi.)
    return ham.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${")
