import re,html,json,sys,urllib.request,os,functools
cache=sys.argv[1]; specs=sys.argv[2:]   # "pv/23:6-11"
os.makedirs(cache,exist_ok=True)
@functools.lru_cache(maxsize=None)
def chapter(bc):
    f=os.path.join(cache,bc.replace('/','_')+'.html')
    if not os.path.exists(f):
        req=urllib.request.Request('https://amp.bibliaonline.com.br/ara/'+bc,headers={'User-Agent':'Mozilla/5.0'})
        open(f,'wb').write(urllib.request.urlopen(req,timeout=30).read())
    h=open(f,encoding='utf-8').read()
    vs={}
    for p in re.findall(r'<p data-v="[^"]*"[^>]*>(.*?)</p>',h,re.S):
        line={}
        for v,body in re.findall(r'<span role="text" data-v="\.(\d+)\."[^>]*>((?:<span[^>]*>[^<]*</span>|[^<])*)</span>',p):
            line[int(v)]=line.get(int(v),'')+' '+html.unescape(re.sub(r'<[^>]+>','',body)).replace('\xa0',' ')
        for v,t in line.items():
            t=re.sub(r'\s+',' ',t).strip()
            t=re.sub(r'\s+([,.;:!?])',r'\1',t)
            if t: vs.setdefault(v,[]).append(t)
    return vs
out={}
for s in specs:
    bc,rng=s.split(':'); a,_,b=rng.partition('-'); b=b or a
    vs=chapter(bc)
    out[s]=[[n,vs.get(n)] for n in range(int(a),int(b)+1)]
print(json.dumps(out,ensure_ascii=False,indent=1))
