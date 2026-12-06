import sys,json,collections
out=open("/tmp/bib/pt_pronuncias.jsonl","w"); n=0; tags=collections.Counter()
for l in sys.stdin:
    try: e=json.loads(l)
    except Exception: continue
    S=[]
    for s in e.get("sounds",[]):
        if "ipa" in s or "audio" in s:
            S.append({k:s[k] for k in ("ipa","tags","raw_tags","audio","ogg_url","mp3_url") if k in s})
            for t in s.get("tags",[])+s.get("raw_tags",[]): tags[t]+=1
    if S:
        out.write(json.dumps({"palavra":e.get("word"),"cl":e.get("pos"),"sons":S},ensure_ascii=False)+"\n"); n+=1
print(n,"palavras com pronúncia"); print(tags.most_common(40))
