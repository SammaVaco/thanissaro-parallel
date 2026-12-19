# usage: python3 -I scripts/remap.py THAN_UID SC_UID  -> repoints inputs/THAN_UID.json to SuttaCentral sutta SC_UID, removes stale alignment
import json,glob,os,sys
D="/workspace/repo/data"; u,n=sys.argv[1],sys.argv[2]
R={};T={}
for f in glob.glob(D+"/bilara/root/pli/ms/sutta/**/*.json",recursive=True):
    b=os.path.basename(f).split("_")[0]
    if b==n or b.startswith(n.rstrip("0123456789")) :
        for k,v in json.load(open(f)).items():
            if k.split(":")[0]==n: R[k]=v
                    
for f in glob.glob(D+"/bilara/translation/en/sujato/sutta/**/*.json",recursive=True):
    for k,v in json.load(open(f)).items():
        if k.split(":")[0]==n: T[k]=v
if not R: sys.exit("no segments for "+n)
p=f"{D}/inputs/{u}.json"; d=json.load(open(p)); d["sc_uid"]=n
d["segments"]=[[k,R[k].strip(),T.get(k,"").strip()] for k in R]
json.dump(d,open(p,"w"),ensure_ascii=False,indent=0)
a=f"{D}/align/{u}.json"
if os.path.exists(a): os.remove(a)
print("remapped",u,"->",n,len(R),"segments")
