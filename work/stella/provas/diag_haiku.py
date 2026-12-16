# DIAGNÓSTICO (OFICINA, mesa 09/12 09:05 — "o Argus não ativa o Haiku"): de onde sairia o gasto do Claude, se há chave e quem está doente.
# Só lê; nunca mostra a chave.
import os, sys, time
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); sys.path.insert(0, L + '/work/stella/central')
sys.path.insert(0, L + '/work/stella'); import casa   # a casa traz a base comum (13/12)
import cotas, escada, ponte_stella
cotas.usar(cotas.CadernoNuvem(lambda projeto: ponte_stella.cracha('argus', projeto)))   # o caderno de verdade, como o plantão
print('plano:', cotas.plano())
for k in ('claude_mes_usd', 'claude_reserva_usd'):
    try: print(k, cotas.periodo(k), cotas._cad().le(cotas.periodo(k)))
    except Exception as e: print(k, 'ERRO', e)
print('bolso agora:', cotas.bolso(0))
for k in ('claude_mes_usd', 'claude_reserva_usd'):
    try: print(k, 'pode:', cotas.pode(k, 0))
    except Exception as e: print(k, 'ERRO', e)
print('chave no ambiente:', bool(os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('STELLA_ANTHROPIC_API_KEY')))
print('saúde na nuvem:', {k: time.ctime(v) for k, v in escada.saude_le().items()})
for n in ('OFICINA', 'Groq', 'Haiku', 'Sonnet', 'Opus'): print(n, 'doente:', escada.doente(n))
if '--chama' in sys.argv:   # uma pergunta mínima ao Haiku (centavos de centavo, dos créditos do mês): por que ele falha?
    d = next(x for x in escada.cfg()['degraus'] if x['nome'] == 'Haiku'); t0 = time.time()
    try: print('Haiku respondeu:', escada._pergunta_degrau(d, 'Responda só {"ok": true} em JSON.', [], prazo=40, b='mes'), '%.1fs' % (time.time() - t0))
    except escada.Pula as e: print('Haiku PULOU:', e, '%.1fs' % (time.time() - t0))
