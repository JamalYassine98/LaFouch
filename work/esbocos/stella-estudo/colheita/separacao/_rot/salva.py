import subprocess as s,glob,sys
S='/home/jamal/.stella/sessoes/esboco'; P='work/esbocos/stella-estudo/colheita/separacao/'
fs=[f[len(S)+1:] for f in glob.glob(S+'/'+P+'*.jsonl')]+[P+'chaves.txt',P+'_rot']
for c in (['git','add']+fs,['git','commit','-qm','ESBOCO-PC · separação da colheita: '+sys.argv[1]+'\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'],['git','push','-q','origin','HEAD:pc/esboco/esboco-1211-170617']):
  r=s.run(c,cwd=S,capture_output=True,text=True); print(c[1],r.returncode,r.stderr[-200:])
