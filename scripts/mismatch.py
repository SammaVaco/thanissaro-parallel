# flag inputs whose Thanissaro text has low vocab overlap with the Sujato text currently paired; suggest best neighbor (±10)
import json,glob,re,collections,os
D="/workspace/repo/data"
tr={}
for f in glob.glob(D+"/bilara/translation/en/sujato/sutta/**/*.json",recursive=True):
    for k,v in json.load(open(f)).items(): tr.setdefault(k.split(":")[0],[]).append(v)
STOP=set("the and of to a in is that this he i it not be with as for are by on his what one you there or so when an from was they these which has have who him those such being said its at if then".split())
def bag(t): return collections.Counter(w for w in re.findall(r"[a-z]+",t.lower()) if w not in STOP and len(w)>2)
def sim(a,b): return sum((a&b).values())/(min(sum(a.values()),sum(b.values()))+1)
log=open(D+"/remap_log.txt").read() if os.path.exists(D+"/remap_log.txt") else ""
fixed=set(l.split()[0] for l in log.splitlines() if l.strip())
out=[]
for f in sorted(glob.glob(D+"/inputs/*.json")):
    d=json.load(open(f)); u=d["uid"]
    if u in fixed: continue
    cur=d.get("sc_uid",u); T=bag(" ".join(d["thanissaro"]))
    s0=sim(T,bag(" ".join(s[2] for s in d["segments"])))
    m=re.match(r'([a-z]+\d*\.?)(\d+)$',cur)
    best=(s0,cur)
    if m:
        for off in range(-12,13):
            c=m.group(1)+str(int(m.group(2))+off)
            if off and c in tr: best=max(best,(sim(T,bag(" ".join(tr[c]))),c))
    if s0<0.2 or (best[1]!=cur and best[0]>s0+0.12):
        out.append((u,best[1],round(s0,2),round(best[0],2)))
for o in out: print(*o)
print(len(out))
json.dump(out,open(D+"/mismatch2.json","w"))
