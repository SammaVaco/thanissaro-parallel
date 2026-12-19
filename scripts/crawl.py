import re, os, sys, urllib.request, concurrent.futures as cf
B="https://www.dhammatalks.org"
OUT="/workspace/repo/data/thanissaro_html"; os.makedirs(OUT,exist_ok=True)
def get(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(B+u,headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read().decode("utf-8","replace")
        except Exception as e: err=e
    print("FAIL",u,err,file=sys.stderr); return ""
idx=["/suttas/DN/","/suttas/MN/","/suttas/SN/","/suttas/AN/"]+[f"/suttas/KN/{x}/" for x in "Dhp Iti Khp StNp Thag Thig Ud".split()]
links=set()
with cf.ThreadPoolExecutor(16) as ex:
    for h in ex.map(get,idx):
        for l in re.findall(r'href="(/suttas/(?:DN|MN|SN|AN|KN)/[^"#]+\.html)"',h): links.add(l)
links=sorted(links); print(len(links))
def dl(l):
    fn=l.replace("/suttas/","").replace("/","__")
    p=os.path.join(OUT,fn)
    if not os.path.exists(p):
        h=get(l)
        if h: open(p,"w").write(h)
with cf.ThreadPoolExecutor(32) as ex: list(ex.map(dl,links))
print("done",len(os.listdir(OUT)))
