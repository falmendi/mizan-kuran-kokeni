# -*- coding: utf-8 -*-
"""BAYATLIK DENETIMI — kanonik degerleri betikten al, butun canli yuzeyleri tara."""
import io,os,re,subprocess,glob

CANLI = ["denetim/08-ON-model-durumu.md","denetim/08-10-sentez.md","denetim/03-05-11-icerik-paralelligi.md",
 "denetim/04b-dilsel-yapi.md","denetim/06-07-biyografik-imkanlar.md","denetim/09-bilimsel-temalar-embriyoloji.md",
 "denetim/11-simetri-kontrolu-sentez.md","denetim/00-ARSIV-YAPISI-VE-SENKRONIZASYON.md",
 "denetim/12b-kaynakca-ve-dogrulanmamis-kaynaklar.md","denetim/12d-okuma-kaydi.md","denetim/13-okur-surumu.md",
 "denetim/DEVIR-NOTU.md","portal/portal.html","yayin-ust/README.md","yayin-ust/DURUM.md",
 "yayin-ust/HARITA.md","yayin-ust/CITATION.cff","yayin-ust/.zenodo.json"]

# ESKI (artik yanlis) degerler -> ne olmali
ESKI = {
 r"0[.,]795":"0.810", r"0[.,]760":"0.775", r"0[.,]865":"0.915", r"1[.,]250":"1.300",
 r"%\s?85[.,]2":"%85,6", r"%\s?86[.,]2":"%86,6", r"%\s?88[.,]0":"%89,2", r"%\s?94[.,]7":"%95,2",
 r"0[.,]365":"0.380 (06/07 kumesi)", r"\+0[.,]105":"+0.055 (ikincil kirilganlik)",
 r"≈%1,8|%1,83":"%1,6 / %1,63", r"b\*\s*≈\s*0[.,]28":"b* ~0.30",
 r"21 tam \+ 4 kismen|21 tam \+ 4 kısmen":"16 tam + 3 kismen",
 r"20 tam \+ 4 kismen|20 tam \+ 4 kısmen":"16 tam + 3 kismen",
 r"\+0[.,]185/\+0[.,]080":"+0.170/+0.065 (03/05/11 dusmanca)",
}
os.chdir("/home/claude")
print("### 1 · ESKI SAYI TARAMASI (canli yuzeyler)\n")
bulundu=0
for f in CANLI:
    if not os.path.exists(f): print("  YOK:",f); continue
    s=io.open(f,encoding="utf-8").read()
    hits=[]
    for pat,dogru in ESKI.items():
        for m in re.finditer(pat,s):
            a=max(0,m.start()-70); b=min(len(s),m.end()+50)
            ctx=s[a:b].replace("\n"," ")
            hits.append((m.group(0),dogru,ctx))
    if hits:
        print("── %s (%d)"%(f,len(hits)))
        for g,d,c in hits[:12]:
            print("    [%s → %s] …%s…"%(g,d,c))
        bulundu+=len(hits)
print("\nTOPLAM SUPHELI: %d\n"%bulundu)
