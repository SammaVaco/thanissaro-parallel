# usage: python3 -I scripts/check.py <alignment.json>  -> prints problems; exit 1 if any
import json,sys
a=json.load(open(sys.argv[1])); d=json.load(open("/workspace/repo/data/inputs/"+a["uid"]+".json"))
seg={s[0]:s[1] for s in d["segments"]}; paras=d["thanissaro"]; bad=0
for u in a["units"]:
    for s in u["seg"]:
        if s not in seg: print("unknown seg",s); bad+=1
    if not any(u["en"] in p for p in paras): print("EN unit not verbatim in any Thanissaro paragraph:",repr(u["en"][:70])); bad+=1
    pali=" ".join(seg.get(s,"") for s in u["seg"])
    for e,p in u.get("pairs",[]):
        if e not in u["en"]: print("EN not found:",repr(e),"in",repr(u["en"][:60])); bad+=1
        if p not in pali: print("PALI not found:",repr(p),"in",repr(pali[:60])); bad+=1
print("OK" if not bad else f"{bad} problems"); sys.exit(1 if bad else 0)
