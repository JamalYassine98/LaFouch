# A PLACA DO PC: a voz e o motor de pensar cabem juntos? (10/12: o degrau PC ficou "doente" às 15:41, quando a voz começou a usar a
# placa; às 16:19 o motor de voz caiu de 20 para 3 passos/s e parou.) Só LÊ e mede — não muda nada no PC.
#   pedido 'estuda' → script work/esbocos/voz-qualidade/medir/placa_disputa.py   (args: "carrega" = também pede ao Ollama que carregue o modelo e mede de novo)
import sys, json, subprocess, urllib.request, time
def roda(a):
    try: return subprocess.run(a, capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception as e: return 'ERRO %r' % e
def placa(titulo):
    print('== %s ==' % titulo)
    print('placa:', roda(['nvidia-smi', '--query-gpu=name,memory.total,memory.used,memory.free,utilization.gpu', '--format=csv,noheader']))
    print('quem usa (processo, MiB):'); print(roda(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory', '--format=csv,noheader']) or '(nvidia-smi não lista por processo no Windows)')
def ollama(caminho, corpo=None, t=120):
    try:
        r = urllib.request.Request('http://localhost:11434' + caminho, data=json.dumps(corpo).encode() if corpo else None, headers={'Content-Type': 'application/json'})
        return json.load(urllib.request.urlopen(r, timeout=t))
    except Exception as e: return {'erro': repr(e)[:200]}
def modelos(titulo):
    p = ollama('/api/ps'); print('== Ollama: %s ==' % titulo)
    if p.get('erro'): print(p['erro']); return
    for m in p.get('models', []): print(' %s · total %.1f GB · na placa %.1f GB · fica até %s' % (m.get('name'), m.get('size', 0) / 1e9, m.get('size_vram', 0) / 1e9, str(m.get('expires_at'))[:19]))
    if not p.get('models'): print(' (nenhum modelo carregado agora)')
placa('agora'); modelos('agora')
t = ollama('/api/tags'); print('modelos instalados:', [(m.get('name'), round(m.get('size', 0) / 1e9, 1)) for m in t.get('models', [])] if not t.get('erro') else t['erro'])
if 'carrega' in sys.argv[1:]:
    t0 = time.time(); r = ollama('/api/generate', {'model': 'qwen3-vl:8b', 'prompt': 'Diga só: ok', 'stream': False, 'options': {'num_predict': 8}}, t=180)
    print('== pedi uma resposta curta ao motor de pensar: %.1f s · %s ==' % (time.time() - t0, r.get('erro') or ('respondeu; carga %.1f s, pensar %.1f s' % (r.get('load_duration', 0) / 1e9, r.get('eval_duration', 0) / 1e9))))
    placa('com o motor de pensar carregado'); modelos('depois')
