import json, os, re, glob, html as H
D="/workspace/repo/data"; S="/workspace/repo/site"
idx=json.load(open(D+"/index.json"))
COLL=[("dn","Dīgha Nikāya"),("mn","Majjhima Nikāya"),("sn","Saṃyutta Nikāya"),("an","Aṅguttara Nikāya"),
      ("kp","Khuddakapāṭha"),("dhp","Dhammapada"),("ud","Udāna"),("iti","Itivuttaka"),("snp","Sutta Nipāta"),("thag","Theragāthā"),("thig","Therīgāthā")]
def coll(u): return re.match(r'[a-z]+',u).group(0)
def keyn(u): return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',u)]
CSS="""body{font-family:Georgia,serif;max-width:1200px;margin:auto;padding:1em 2em;color:#222;background:#fdfcf8;line-height:1.55}
a{color:#7a4b12}h1{font-weight:normal}.nav{font-size:.9em;margin-bottom:1em}
.unit{display:grid;grid-template-columns:1fr 1fr;gap:2em;padding:.5em 0;border-bottom:1px solid #eee}
.pali{font-style:italic;color:#333}
.sid{font-size:.65em;color:#aaa;font-family:sans-serif;margin-right:.4em}
.w{border-bottom:1px dotted #c9a66b;cursor:pointer;border-radius:3px;transition:background .1s}
.w.on{background:#ffd966;border-bottom-color:#b8860b}
.legend{font-family:sans-serif;font-size:.85em;color:#666;background:#f4efe3;padding:.5em 1em;border-radius:6px}
.na{color:#a33}.toc a{display:inline-block;min-width:7em;margin:.1em .3em}.ok{color:#2a7}
@media(max-width:700px){.unit{grid-template-columns:1fr}}"""
JS="""document.addEventListener('mouseover',e=>{const t=e.target.closest('.w');document.querySelectorAll('.w.on').forEach(x=>x.classList.remove('on'));if(t)document.querySelectorAll('.w[data-k="'+t.dataset.k+'"]').forEach(x=>x.classList.add('on'))});"""
FN=re.compile(r"(?<=[A-Za-z\u00C0-\u024F\u1E00-\u1EFF.,;’”?!)])\d{1,2}(?=[\s—–,.;:!?’”)\]]|$)")
def nofn(h): return FN.sub("",h)
def mark(text,items,fn=False):
    # items: list of (substring,key) -> html with spans, non-overlapping first-fit
    occ=[]; used=[]
    for sub,k in items:
        if not sub: continue
        st=0
        while True:
            i=text.find(sub,st)
            if i<0: break
            if not any(i<b and i+len(sub)>a for a,b in used):
                used.append((i,i+len(sub))); occ.append((i,i+len(sub),k)); break
            st=i+1
    occ.sort(); out=[]; p=0
    skip=set(i for m in FN.finditer(text) for i in range(m.start(),m.end())) if fn else set()
    E=lambda a,b:H.escape("".join(text[i] for i in range(a,b) if i not in skip))
    for a,b,k in occ:
        out.append(E(p,a)); out.append(f'<span class="w" data-k="{k}">{E(a,b)}</span>'); p=b
    out.append(E(p,len(text))); return "".join(out)
def page(title,body,depth=1):
    up="../"*depth
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{H.escape(title)}</title><style>{CSS}</style></head><body><div class="nav"><a href="{up}index.html">← All suttas</a></div>{body}<script>{JS}</script></body></html>'
status={}
for u,fn,title,nw in idx:
    d=json.load(open(f"{D}/inputs/{u}.json")); seg={s[0]:s for s in d["segments"]}
    ap=f"{D}/align/{u}.json"; c=coll(u); os.makedirs(f"{S}/{c}",exist_ok=True)
    src="https://www.dhammatalks.org/suttas/"+fn.replace("__","/")
    head=f'<h1>{H.escape(title)}</h1><p class="legend">Left: Ṭhānissaro Bhikkhu’s translation (<a href="{src}">dhammatalks.org</a>). Right: Pāli (Mahāsaṅgīti edition, <a href="https://suttacentral.net/{d.get("sc_uid",u)}/pli/ms">SuttaCentral</a>). Hover a dotted word to light up its counterpart.</p>'
    rows=[]; ok=False
    parts=sorted(glob.glob(f"{D}/align/parts/{u}__*.json"))
    if parts:
        units=[]
        for pf in parts:
            try: units+=json.load(open(pf)).get("units",[])
            except Exception as ex: print("BADPART",pf,ex)
        json.dump({"uid":u,"units":units},open(ap,"w"),ensure_ascii=False)
    if os.path.exists(ap):
        try:
            a=json.load(open(ap)); ok=True; n=0; mg=[]
            for un in a["units"]:
                if mg and list(mg[-1].get("seg",[]))==list(un.get("seg",[])):
                    off=mg[-1]; sep=" "
                    off["pairs"]=off.get("pairs",[])+un.get("pairs",[]); off["en"]=off.get("en","")+sep+un.get("en","")
                else: mg.append(dict(un))
            for ui,un in enumerate(mg):
                allp=" ".join(seg[x][1] for x in un.get("seg",[]) if x in seg)
                pairs=[(e,p,f"{ui}_{j}") for j,(e,p) in enumerate(un.get("pairs",[])) if p and p in allp and e in un.get("en","")]
                en=mark(un.get("en",""),[(e,k) for e,p,k in pairs],fn=True)
                remaining=[(p,k) for e,p,k in pairs]; pl=[]
                for sid in un.get("seg",[]):
                    if sid not in seg: continue
                    s=seg[sid]; here=[(p,k) for p,k in remaining if p in s[1]]
                    pl.append(f'<span class="sid">{sid}</span>{mark(s[1],here)} ')
                    remaining=[x for x in remaining if x not in here]
                rows.append(f'<div class="unit"><div>{en}</div><div class="pali">{"".join(pl)}</div></div>')
            if not rows: ok=False
        except Exception as ex: ok=False; rows=[]; print("BAD",u,ex)
    if not ok:
        rows.append('<p class="na">Word alignment not yet available for this sutta — showing texts side by side.</p><div class="unit"><div>'+"".join(f"<p>{nofn(H.escape(p))}</p>" for p in d["thanissaro"])+'</div><div class="pali">'+"".join(f'<p><span class="sid">{s[0]}</span>{H.escape(s[1])}</p>' for s in d["segments"])+'</div></div>')
    status[u]=ok
    open(f"{S}/{c}/{u}.html","w").write(page(title,head+"".join(rows)))
na=sum(status.values()); body=f'<h1>Ṭhānissaro Bhikkhu’s suttas aligned to the Pāli</h1><p class="legend">{len(idx)} suttas · {na} word-aligned (marked <span class="ok">●</span>)</p>'
byc={}
for u,fn,title,nw in idx: byc.setdefault(coll(u),[]).append((u,title))
for c,name in COLL:
    if c not in byc: continue
    body+=f'<h2>{name}</h2><div class="toc">'+"".join(f'<a href="{c}/{u}.html" title="{H.escape(t)}">{"<span class=ok>●</span> " if status[u] else ""}{u.upper() if c in("dn","mn","sn","an") else u}</a>' for u,t in sorted(byc[c],key=lambda x:keyn(x[0])))+'</div>'
open(f"{S}/index.html","w").write(page("Thanissaro–Pāli alignments",body,0).replace('<div class="nav"><a href="index.html">← All suttas</a></div>',''))
print("rendered",len(idx),"aligned",na)
