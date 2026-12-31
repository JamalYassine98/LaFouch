#!/usr/bin/env python3
"""O status do trabalho (aprovado pelo dono 19/11 23:28; em uso desde 19/11 23:50). UMA SESSÃO SÓ desde 20/12/2026 (dono: "essas sessões
estão todas obsoletas, só ficou o claudinho" · "Você é o claudinho"): saíram os recados entre sessões e a trava "outra sessão marcou este
arquivo"; o que estava parado foi para work/obsoletos/status-das-sessoes-20-12/.
Estrutura (dentro de docs/status/):
  sessoes/CLAUDINHO.json     o que está sendo feito agora + as últimas mudanças
  fila/<NN>-<assunto>.md     um item da Fila por arquivo (estado na 1ª linha)
  pc/<id>.json               os pedidos de trabalho aos olhos do Argus no PC
  ../STATUS.md               MONTADO por este comando (ninguém edita à mão)
Comandos:
  status.py ler   CLAUDINHO                      mostra o que está em andamento e a Fila
  status.py comeco CLAUDINHO "assunto" arq1 arq2 anota o que vai mexer
  status.py fim   CLAUDINHO "resumo"             anota em 'últimas' e monta o STATUS.md
  status.py fila  CLAUDINHO <NN-assunto> "estado" ["descrição"]   cria/atualiza item da Fila
  status.py pede-pc ARGUS "tarefa" [haiku|sonnet|opus] [estudo]   o Argus no PC faz o trabalho, repartindo entre os olhos dele (aprovado 08/12; os olhos sem nome: 28/12)
  status.py pc <id>                              o andamento/resultado do pedido (o que mudou no ramo dele)
  status.py para-pc <id>                         para o pedido no PC
  status.py nota-pc <id> certo|corrigido ["o que foi corrigido"]   a NOTA do resultado do olho (dono 11/12: o acerto precisa de número)
  status.py notas                                quantos resultados de olho saíram certos e quantos foram corrigidos
Cada comando: git fetch + rebase antes; commit + push depois (tenta de novo se der conflito).\nSe não der para juntar ou enviar, PARA com 'PAROU:' e sai com código 2 (nunca fica pela metade nem em silêncio)."""
import sys,os,glob,time,json,subprocess
RAIZ=os.environ.get('LF_RAIZ','/home/claude/lafouch');GIT=os.environ.get('LF_GIT','1')=='1'
def _raiz_do_status(r):
  """O status mora no main e só no main (conserto 26/11, recado APP 13:24: rodado num ramo, o rebase+push HEAD:main publicou o
  commit do ramo). Fora do main, o comando trabalha numa cópia de trabalho própria do main (<raiz>-status), e o ramo nunca é tocado."""
  if not GIT: return r
  ramo=subprocess.run(['git','-C',r,'rev-parse','--abbrev-ref','HEAD'],capture_output=True,text=True).stdout.strip()
  if ramo=='main': return r
  wt=r.rstrip('/')+'-status'
  if not os.path.isdir(os.path.join(wt,'docs')):
    subprocess.run(['git','-C',r,'fetch','-q','origin','main'],capture_output=True)
    subprocess.run(['git','-C',r,'worktree','prune'],capture_output=True)
    if subprocess.run(['git','-C',r,'worktree','add','-q','-B','lf-status',wt,'origin/main'],capture_output=True).returncode:
      sys.exit('PAROU: não consegui abrir a cópia do main para o status (%s).'%wt)
  return wt
RAIZ=_raiz_do_status(RAIZ);D=os.path.join(RAIZ,'docs','status')
def git(*a):
  if GIT: return subprocess.run(['git','-C',RAIZ]+list(a),capture_output=True,text=True)
class Para(Exception): pass
def puxa():
  """Um só caminho (conserto 20/11, recado SITE 01:20 + commits da S435 que ficaram só no aparelho):
  busca funda o bastante para achar o ponto comum, rebase guardando o que está solto (autostash);
  se o rebase não fecha, DESFAZ e PARA avisando — nunca commita no meio de um rebase."""
  if not GIT: return
  git('config','merge.ours.driver','true')  # docs/STATUS.md é montado: no conflito fica qualquer lado e é montado de novo
  if os.path.exists(os.path.join(RAIZ,'.git','shallow')): git('fetch','-q','--unshallow','origin','main')
  git('fetch','-q','origin','main')
  encolheu()
  r=git('rebase','-q','--autostash','origin/main')
  if r.returncode:
    git('rebase','--abort')
    raise Para('não consegui juntar com o main (conflito em: %s). Nada foi enviado. Resolva o conflito e rode de novo.'%(git('diff','--name-only','--diff-filter=U').stdout.strip() or (r.stderr or r.stdout).strip()[:200]))
SO_CRESCE=('docs/MEMORIA-PROJETO.md','docs/FALTA-APROVAR-15-11.md')
def encolheu():
  """Trava (20/11, depois de dois commits regravarem a memória e a lista viva só com a linha nova — 1,3 MB sumiram do arquivo):
  esses textos só crescem (CLAUDE.md regra 8). Se a cópia deste aparelho (guardada ou solta) ficou menor que a do main, PARA antes de juntar/enviar."""
  for f in SO_CRESCE:
    o=git('cat-file','-s','origin/main:'+f)
    if o.returncode: continue
    main=int(o.stdout.strip() or 0);h=git('cat-file','-s','HEAD:'+f);aqui=int(h.stdout.strip() or 0) if h.returncode==0 else main
    try: solto=os.path.getsize(os.path.join(RAIZ,f))
    except OSError: solto=aqui
    base=git('merge-base','HEAD','origin/main').stdout.strip();b=git('cat-file','-s',base+':'+f) if base else None
    antes=int(b.stdout.strip() or 0) if b is not None and b.returncode==0 else 0
    if min(aqui,solto)<antes*0.9: raise Para('%s ENCOLHEU neste aparelho (%d → %d bytes). Esse arquivo só cresce: acrescente no fim, nunca regrave. Recupere com: git checkout origin/main -- %s  e acrescente de novo a sua linha.'%(f,antes,min(aqui,solto),f))
def envia(msg):
  monta()
  if not GIT: return
  git('add','docs/status','docs/STATUS.md');git('commit','-qm',msg)
  for _ in range(4):
    if git('push','-q','origin','HEAD:main').returncode==0: return
    puxa();monta();git('add','docs/STATUS.md');git('commit','-qm','status: montado de novo')
  raise Para('o envio falhou 4 vezes: o status ficou SÓ neste aparelho. Rode o comando de novo.')
def le(p):
  try: return open(p,encoding='utf-8').read()
  except: return ''
def sess(n):
  p=os.path.join(D,'sessoes',n+'.json')
  try: return json.load(open(p))
  except: return {'nome':n,'agora':'','arquivos':[],'ultimas':[]}
def grava(n,o):
  os.makedirs(os.path.join(D,'sessoes'),exist_ok=True);json.dump(o,open(os.path.join(D,'sessoes',n+'.json'),'w'),ensure_ascii=False,indent=1)
def bateria(o):
  """A BATERIA DOS OLHOS (dono 08/12): a cada comeco/fim, o peso da conversa desta sessão (work/stella/robos/argus/bateria.py) vai no estado dela —
  o Argus lê e diz quem deve renascer; e a própria sessão vê o conselho no comeco e no fim (11/12: a bateria nova ativa a Fênix).
  Sem o registro da conversa aqui, só a pausa fala (bateria.sem_medida)."""
  try:
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'work','stella','robos','argus'));import bateria as B
    a=B.conversa()
    m=B.agora(a) if a else B.sem_medida(max([u.get('t',0) for u in o.get('ultimas') or []]+[0]))
    if m: o['bateria']=dict(m,em=time.time())
    return m and B.linha(m)
  except Exception: return None
def todas(): return [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(D,'sessoes','*.json')))]
def enderecos(dias=30):
  """o endereço MAIS NOVO da conversa da sessão (dono 21:47, botão "Chamar ›" da Reunião): tirado das assinaturas Claude-Session dos
  commits que ela mesma escreve com a assinatura ('CLAUDINHO: …' — os commits que este comando faz sozinho não levam assinatura). A
  sessão que renasce assina com o endereço novo no 1º commit."""
  import re
  try: out=subprocess.run(['git','-C',RAIZ,'log','--since=%d days ago'%dias,'--format=%x1e%s%x1f%b'],capture_output=True,text=True).stdout
  except Exception: return {}
  e={};S=todas()
  for r in out.split('\x1e')[1:]:
    s,b=(r.split('\x1f',1)+[''])[:2]
    m=re.search(r'Claude-Session: (https://claude\.ai/code/session_[A-Za-z0-9]+)',b)
    q=re.match(r'status: ([A-Z]+)\b',s) or re.match(r'([A-Z]+):',s)
    if m and q and q.group(1) in S and q.group(1) not in e: e[q.group(1)]=m.group(1)
  return e
def monta():
  json.dump(enderecos(),open(os.path.join(D,'sessoes.json'),'w'),indent=1,sort_keys=True)
  L=['# STATUS — MONTADO AUTOMATICAMENTE por tools/status.py (NÃO editar à mão)','',le(os.path.join(D,'cabecalho.md')).strip(),'','## Em andamento','','| Sessão | Agora | Arquivos |','|---|---|---|']
  for s in todas():
    o=sess(s)
    if o['agora']: L.append('| %s | %s | %s |'%(s,o['agora'],', '.join(o['arquivos']) or '—'))
  L+=['','## Fila','']
  for p in sorted(glob.glob(os.path.join(D,'fila','*.md'))): L.append('- **%s** — %s'%(os.path.basename(p)[:-3],le(p).split('\n')[0]))
  L+=['','Histórico antigo (até 19/11 23:50): docs/status/historico-antigo.md','']
  ult=[]
  for s in todas(): ult+=[(u['t'],s,u['r']) for u in sess(s)['ultimas']]
  L+=['','## Últimas mudanças (a mais nova em cima)','']+['- %s — %s: %s'%(time.strftime('%d/%m %H:%M',time.localtime(t)),s,r) for t,s,r in sorted(ult,reverse=True)[:25]]
  open(os.path.join(RAIZ,'docs','STATUS.md'),'w',encoding='utf-8').write('\n'.join(L)+'\n')
def main(a):
  c=a[0];puxa()
  if c=='ler':
    n=a[1];print('== Em andamento ==')
    for s in todas():
      o=sess(s)
      if o['agora']: print(' %-22s %s  [%s]'%(s,o['agora'],', '.join(o['arquivos'])))
    print('== Fila ==')
    for p in sorted(glob.glob(os.path.join(D,'fila','*.md'))): print(' ',os.path.basename(p)[:-3],'—',le(p).split('\n')[0][:100])
    return 0
  if c=='comeco':
    n,ass,arqs=a[1],a[2],a[3:]
    o=sess(n);o['agora']=ass;o['arquivos']=arqs;b=bateria(o);grava(n,o);envia('status: %s começa %s'%(n,ass));print('ok, marcado')
    if b and o.get('bateria',{}).get('renascer'): print(b+' — work/esbocos/FENIX.md')
    return 0
  if c=='fim':
    n,res=a[1],a[2];o=sess(n)
    o['ultimas']=([{'t':time.time(),'r':res}]+o['ultimas'])[:10];o['agora']='';o['arquivos']=[];b=bateria(o);grava(n,o);envia('status: %s terminou — %s'%(n,res));print('ok, anotado')
    if b and o['bateria'].get('renascer'): print(b+' — work/esbocos/FENIX.md')
    return 0
  if c=='fila':
    # status.py fila <SESSAO> <NN-assunto> "estado" ["descrição"]  — cria ou atualiza um item (1ª linha = estado)
    n,nome,est=a[1],a[2],a[3];os.makedirs(os.path.join(D,'fila'),exist_ok=True);f=os.path.join(D,'fila',nome+'.md');ant=le(f).split('\n',1)
    desc=a[4] if len(a)>4 else (ant[1] if len(ant)>1 else '')
    open(f,'w',encoding='utf-8').write(est+'\n'+desc.strip()+'\n');envia('status: fila %s — %s (%s)'%(nome,est[:60],n));print('ok, fila atualizada');return 0
  if c=='pede-pc':
    # SESSÕES POTENCIADAS (work/esbocos/sessoes-potenciadas, aprovado 08/12): o pedido ao Argus no PC (o plantão: work/stella/central/trabalho.py)
    # extras (em qualquer ordem): o modelo (haiku|sonnet|opus) e "estudo" — o pedido que pode rodar ao lado de outro estudo do mesmo papel (A COLHEITA, dono 11/12 22:20)
    papel=a[1].upper();tarefa=a[2];ex=[x.lower() for x in a[3:]];mod=next((x for x in ex if x!='estudo'),None)
    pid='%s-%s-%03d'%(papel.lower(),time.strftime('%m%d-%H%M%S'),int(time.time()*1000)%1000)   # (o milésimo: vários pedidos no mesmo segundo)
    commit=(git('rev-parse','origin/main').stdout.strip() if GIT else '0'*40)
    o={'id':pid,'papel':papel,'tarefa':tarefa,'commit':commit,'quem':papel,'em':time.strftime('%Y-%m-%d %H:%M:%S')}
    if mod: o['modelo']=mod
    if 'estudo' in ex: o['estudo']=True
    os.makedirs(os.path.join(D,'pc'),exist_ok=True);json.dump(o,open(os.path.join(D,'pc',pid+'.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    envia('status: %s pede ao PC %s'%(papel,pid));print('ok, pedido ao PC:',pid);return 0
  if c=='nota-pc':
    pid,nota=a[1],a[2].lower();f=os.path.join(D,'pc',pid+'.json')
    if nota not in ('certo','corrigido'): print('a nota é: certo ou corrigido');return 2
    try: o=json.load(open(f,encoding='utf-8'))
    except Exception: print('não achei o pedido',pid);return 2
    o['nota']={'nota':nota,'porque':a[3] if len(a)>3 else '','em':time.strftime('%Y-%m-%d %H:%M:%S')}
    json.dump(o,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1);envia('status: nota do pedido %s — %s'%(pid,nota));print('ok, anotado:',nota);return 0
  if c=='notas':
    N={'certo':[],'corrigido':[]};sem=0
    for f in sorted(glob.glob(os.path.join(D,'pc','*.json'))):
      try: o=json.load(open(f,encoding='utf-8'))
      except Exception: continue
      n=(o.get('nota') or {}).get('nota')
      if n in N: N[n].append((o.get('id'),(o.get('nota') or {}).get('porque','')))
      else: sem+=1
    t=len(N['certo'])+len(N['corrigido'])
    print('olhos com nota: %d · certo %d · corrigido %d%s · sem nota %d'%(t,len(N['certo']),len(N['corrigido']),(' (%d%% de acerto)'%round(100*len(N['certo'])/t)) if t else '',sem))
    for i,p in N['corrigido']: print('  corrigido %s: %s'%(i,p))
    return 0
  if c in ('pc','para-pc'):
    pid=a[1];f=os.path.join(D,'pc',pid+'.json')
    try: o=json.load(open(f,encoding='utf-8'))
    except Exception: print('não achei o pedido',pid);return 2
    if c=='para-pc':
      o['para']=True;json.dump(o,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1);envia('status: parar o pedido %s'%pid);print('ok, pedido de parar enviado: o PC para quando o aviso do envio chegar a ele');return 0
    rm='pc/%s/%s'%(o['papel'].lower(),pid)
    if GIT: git('fetch','-q','origin','+refs/heads/%s:refs/remotes/origin/%s'%(rm,rm))
    r=git('show','origin/%s:docs/status/pc/resultados/%s.json'%(rm,pid)) if GIT else None
    if not r or r.returncode: print('o PC ainda não começou %s (o plantão acorda pelo aviso do envio, sem relógio; o PC pode estar desligado)'%pid);return 0
    v=json.loads(r.stdout);print('estado:',v.get('estado'),'·',v.get('modelo') or '','·',v.get('minutos') or '','min ·',v.get('motivo') or '')
    if v.get('resumo'): print(v['resumo'])
    print(git('diff','--stat','%s...origin/%s'%(o['commit'],rm)).stdout.strip());return 0
if __name__=='__main__':
  try: sys.exit(main(sys.argv[1:]) or 0)
  except Para as e: print('PAROU:',e);sys.exit(2)
