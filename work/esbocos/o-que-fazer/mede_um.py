# UMA leitura de verdade pelo Intelecto da conversa (só mede, não grava): ele lê uma fala inteira (a página de sempre, com o livro e a conversa)? Quantos pedaços tem o pedido, e o que o servidor disse dele?
import sys, os, time, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
import intelecto; from intelecto import maior
import bibliotecaria, aprende
maior.lembra = lambda *a, **k: None; bibliotecaria.junta = lambda *a, **k: None
SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'mede-um.txt'); out = []
def diz(*a): print(*a, flush=True); out.append(' '.join(map(str, a))); open(SAIDA, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
_p = maior._pede
def pede(porta, caminho, corpo=None, **k):
    t = time.time()
    try: r = _p(porta, caminho, corpo, **k)
    except Exception as e:
        try: d = e.read().decode('utf-8', 'replace')[:300]
        except Exception: d = ''
        if corpo: diz('  PEDIDO %s (%d letras) → ERRO %s %s' % (caminho, len(str(corpo.get('prompt') or corpo)), e, d))
        raise
    if corpo and isinstance(r, dict): diz('  PEDIDO %s (%d letras) → ok em %.1f s · pedaços lidos: %s (do que já tinha lido: %s) · cortado: %s' % (caminho, len(str(corpo.get('prompt') or corpo)), time.time() - t, r.get('tokens_evaluated'), r.get('tokens_cached'), r.get('truncated')))
    return r
maior._pede = pede
if __name__ == '__main__':
    diz('de pé:', maior.vivo(prazo=3), '· o comando:', ' '.join((maior._comando(maior.PORTA) or '?').split()[1:])[-220:])
    try: diz('o servidor diz:', {k: v for k, v in (_p(maior.PORTA, '/props') or {}).get('default_generation_settings', {}).items() if k in ('n_ctx',)})
    except Exception as e: diz('props:', e)
    for f in ('Stella, que dia bonito hoje, não acha?', 'Me conta uma coisa que você aprendeu esta semana'):
        t = time.time()
        try: R, para = aprende.pela_mesa(f, 'stella', tuple(casa.mesa('dono')), quem='dono'); diz('"%s" → responde %s · faz: %s · entendeu: %s · %.1f s' % (f, R, intelecto.decidiu(f), intelecto.entendeu(f), time.time() - t))
        except Exception as e: diz('"%s" → ERRO %s' % (f, str(e)[:200]))
