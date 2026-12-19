import re, os, json, glob, html as H
D="/workspace/repo/data"; SRC=D+"/thanissaro_html"; OUT=D+"/inputs"; os.makedirs(OUT,exist_ok=True)
# index bilara files
root={}; tr={}
for f in glob.glob(D+"/bilara/root/pli/ms/sutta/**/*.json",recursive=True): root[os.path.basename(f).split("_")[0]]=f
for f in glob.glob(D+"/bilara/translation/en/sujato/sutta/**/*.json",recursive=True): tr[os.path.basename(f).split("_")[0]]=f
def keyn(u): return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',u)]
dhp=sorted([k for k in root if k.startswith("dhp")],key=keyn)
def find_uid(u):
    if u in root: return u
    # ranges e.g. an1.1-10, sn56.?? ; find range file containing number
    m=re.match(r'([a-z]+\d*\.?)(\d+)$',u)
    if not m: return None
    pre,n=m.group(1),int(m.group(2))
    for k in root:
        mm=re.match(re.escape(pre)+r'(\d+)-(\d+)$',k)
        if mm and int(mm.group(1))<=n<=int(mm.group(2)): return k
    return None
def to_uid(fn):
    b=fn[:-5]; p=b.split("__")
    n=p[-1]
    if p[0] in("DN","MN"): m=re.match(r'(DN|MN)0*(\d+)$',n); return m and f"{p[0].lower()}{m.group(2)}"
    if p[0] in("SN","AN"): m=re.match(r'(SN|AN)(\d+)_(\d+)$',n); return m and f"{p[0].lower()}{m.group(2)}.{m.group(3)}"
    c=p[1]
    if c=="Dhp": m=re.match(r'Ch(\d+)$',n); return m and dhp[int(m.group(1))-1]
    if c=="Khp": m=re.match(r'khp(\d+)$',n); return m and f"kp{m.group(1)}"
    if c=="Iti": m=re.match(r'iti0*(\d+)$',n); return m and f"iti{m.group(1)}"
    for pfx,sc in (("StNp","snp"),("Thag","thag"),("Thig","thig"),("Ud","ud")):
        if c==pfx: m=re.match(r'[A-Za-z]+(\d+)_(\d+)$',n); return m and f"{sc}{m.group(1)}.{m.group(2)}"
def clean(s):
    s=re.sub(r'<sup.*?</sup>','',s,flags=re.S); s=re.sub(r'<br\s*/?>',' / ',s); s=re.sub(r'<[^>]+>','',s)
    return re.sub(r'\s+',' ',H.unescape(s)).strip()
def extract(h):
    i=h.find('<div id="sutta"'); j=h.find('<!--end:sutta-->')
    s=h[i:j] if i>=0 else ""
    s=re.sub(r'<div class="note.*',"",s,flags=re.S)   # drop notes onward
    s=re.sub(r'<p class="seealso.*?</p>','',s,flags=re.S)
    title=clean((re.search(r'<h1.*?</h1>',s,re.S) or [""])[0]) if re.search(r'<h1',s) else ""
    paras=[]
    for m in re.finditer(r'<(p|h[2-4]|div class="verse[^"]*"|li)[^>]*>(.*?)</(p|h[2-4]|div|li)>',s,re.S):
        tag,inner=m.group(1),m.group(2)
        t=clean(inner)
        if not t: continue
        if re.fullmatch(r'\s*<em>.*</em>\s*',inner.strip(),re.S) and len(t)>150: continue  # intro paragraphs
        if tag.startswith("h") and t.lower() in ("introduction",): continue
        paras.append(t)
    return title,paras
idx=[]
for fn in sorted(os.listdir(SRC)):
    u=to_uid(fn); 
    if not u: continue
    k=find_uid(u)
    if not k or k not in tr: print("NOMATCH",fn,u); continue
    title,paras=extract(open(os.path.join(SRC,fn)).read())
    if not paras: print("EMPTY",fn); continue
    R=json.load(open(root[k])); T=json.load(open(tr[k]))
    if k!=u:  # range file: keep only segments for this sutta
        R={a:b for a,b in R.items() if a.split(":")[0]==u} or R; T={a:b for a,b in T.items() if a in R}
    segs=[[sid,R[sid].strip(),T.get(sid,"").strip()] for sid in R]
    rec={"uid":u,"src":fn,"title":title,"thanissaro":paras,"segments":segs}
    json.dump(rec,open(f"{OUT}/{u}.json","w"),ensure_ascii=False,indent=0)
    idx.append([u,fn,title,sum(len(p.split()) for p in paras)])
json.dump(idx,open(D+"/index.json","w"),ensure_ascii=False)
print(len(idx),"suttas; words:",sum(x[3] for x in idx))
