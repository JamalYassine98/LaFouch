import pyarrow.parquet as pq,json,os,subprocess,sys,collections
B="https://huggingface.co/datasets/fixie-ai/common_voice_17_0/resolve/main/"
OUT="/tmp/cv/acervo"; os.makedirs(OUT,exist_ok=True)
for L in sys.argv[1:]:
    tree=json.loads(subprocess.check_output(["curl","-s",f"https://huggingface.co/api/datasets/fixie-ai/common_voice_17_0/tree/main/{L}"]))
    import collections
    cnt=collections.Counter()
    if os.path.exists(f"{OUT}/{L}.tsv"):
        for l in open(f"{OUT}/{L}.tsv"):
            r=l.rstrip("\n").split("\t"); cnt[(r[0],r[7],r[8])]+=1
    meta=open(f"{OUT}/{L}.tsv","a")
    for x in tree:
        p=x["path"]; tmp="/tmp/cv/shard.parquet"
        if os.path.exists(f"{OUT}/.feito-{p.replace('/','_')}"): continue
        subprocess.run(["curl","-sL","--retry","3","-o",tmp,B+p],check=True)
        t=pq.read_table(tmp).to_pylist(); n=0
        for r in t:
            if not (r["accent"] or r["variant"]): continue
            k=(r["client_id"],str(r["accent"]).replace("\t"," ").replace("\n"," "),str(r["variant"]))
            if cnt[k]>=20: continue
            cnt[k]+=1
            d=f"{OUT}/{L}/clips"; os.makedirs(d,exist_ok=True)
            r["path"]=os.path.basename(r["path"]); open(f"{d}/{r["path"]}","wb").write(r["audio"]["bytes"])
            meta.write("\t".join(str(r[k]).replace("\t"," ").replace("\n"," ") for k in ["client_id","path","sentence","up_votes","down_votes","age","gender","accent","variant"])+"\n"); n+=1
        meta.flush(); os.remove(tmp); open(f"{OUT}/.feito-{p.replace('/','_')}","w").close()
        print(p,len(t),"guardou",n,flush=True)
