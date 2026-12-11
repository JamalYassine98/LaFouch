import sys,os,glob,subprocess
B=os.path.dirname(os.path.abspath(__file__))
M=dict(a.split('=') for a in sys.argv[1:])
for p in glob.glob(os.path.join(B,'*.txt')):
  L=open(p).read().split('\n'); out=[]
  for l in L:
    f=l.split(';')
    if len(f)>1 and f[1] in M: f[1]=M[f[1]]
    out.append(';'.join(f))
  open(p,'w').write('\n'.join(out))
os.remove(os.path.join(os.path.dirname(B),'chaves.txt'))
ordem=[l.strip() for l in open(os.path.join(B,'ordem.lst')) if l.strip()]
for a in ordem:
  if os.path.exists(os.path.join(B,a.replace('.jsonl','.txt'))):
    subprocess.run(['python3',os.path.join(B,'etq.py'),a])
