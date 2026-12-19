# Detect AN (and SN) numbering offsets by comparing Thanissaro vs Sujato English vocab for neighbors
import json,glob,os,re,collections
D="/workspace/repo/data"
tr={}
for f in glob.glob(D+"/bilara/translation/en/sujato/sutta/**/*.json",recursive=True):
    for k,v in json.load(open(f)).items(): tr.setdefault(k.split(":")[0],[]).append(v)
root={}
for f in glob.glob(D+"/bilara/root/pli/ms/sutta/**/*.json",recursive=True):
    for k,v in json.load(open(f)).items(): root.setdefault(k.split(":")[0],[]).append((k,v))
STOP=set("the and of to a in is that this he i it not be with as for are by on his what one you there or so when an from was they these which has have who him those such being said its at if then".split())
def bag(t): return collections.Counter(w for w in re.findall(r"[a-z]+",t.lower()) if w not in STOP and len(w)>2)
def sim(a,b):
    inter=sum((a&b).values()); return inter/ (min(sum(a.values()),sum(b.values()))+1)
out=[]
for f in sorted(glob.glob(D+"/inputs/an*.json"))+sorted(glob.glob(D+"/inputs/sn*.json")):
    d=json.load(open(f)); u=d["uid"]; m=re.match(r'([a-z]+\d+\.)(\d+)$',u)
    if not m: continue
    T=bag(" ".join(d["thanissaro"]))
    best=(sim(T,bag(" ".join(tr.get(u,[])))),0)
    for off in (-3,-2,-1,1,2,3):
        c=m.group(1)+str(int(m.group(2))+off)
        if c in tr: best=max(best,(sim(T,bag(" ".join(tr[c]))),off))
    s0=sim(T,bag(" ".join(tr.get(u,[]))))
    if best[1]!=0 and best[0]>s0+0.12:
        nu=m.group(1)+str(int(m.group(2))+best[1])
        out.append((u,nu,round(s0,2),round(best[0],2)))
for o in out: print(*o)
json.dump(out,open(D+"/renumber.json","w"))
print(len(out),"remaps")
