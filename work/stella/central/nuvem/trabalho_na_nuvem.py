"""UM TRABALHO DO CLAUDINHO, NA NUVEM: o PC está desligado, e uma máquina do GitHub faz o que ele faria.

    o pedido entra no main (docs/status/pc/<id>.json), e a máquina acorda (.github/workflows/olho-nuvem.yml; também de 15 em 15 minutos, por relógio)
    → ◇ o PC está presente? é dele · não deu para ler? faz só o que espera há 6 minutos
    → a mesma cabeça do PC (caminho_da_cabeca), pagando igual: o plano primeiro, depois os créditos. A resposta diz que foi a nuvem, e o PC não a refaz

É a segunda metade da página "A NUVEM" do circuito; a primeira, a conversa, é conversa_na_nuvem."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, time
import caminho_da_cabeca, conversa_na_nuvem, escada, pedido_a_cabeca as pedido, resposta_da_cabeca as resposta, vagas

ESPERA = 6 * 60                                          # segundos: sem conseguir ler a presença, o que passa disto sem resposta é porque o PC não está
DE_CADA_VEZ = 8


def faz():
    """A MÁQUINA ACORDOU → como acabou, ou None: não havia o que fazer"""
    if not (escada._plano_aqui() or caminho_da_cabeca.chave()): print('o Argus na nuvem: sem o login do plano nem a chave dos créditos no cofre'); return None
    raiz, pc = casa.raiz(), conversa_na_nuvem.o_pc_esta(); P = o_que_ficou(raiz, pc)[:DE_CADA_VEZ]
    print('o Argus na nuvem: o PC está %s · %d pedido(s) para mim' % ({True: 'LIGADO (é dele)', False: 'desligado'}.get(pc, 'sem notícia (só o que espera há %d min)' % (ESPERA // 60)), len(P)), flush=True)
    if not P: return None
    print('o Argus na nuvem: acordo com %s' % ', '.join('%s (%s)' % (p['id'], p['papel']) for p in P), flush=True)
    try: estado = trabalha(raiz, P)
    except Exception as e: estado = 'erro: %s' % str(e)[:200]
    print('o Argus na nuvem → %s' % estado, flush=True); return estado


def o_que_ficou(raiz, pc, agora=None):
    """os pedidos que o PC não vai pegar, do mais velho para o mais novo"""
    agora = agora or time.time(); ficou = []
    for bruto in [] if pc else pedido.todos(raiz):
        try: p = pedido.valida(bruto)
        except ValueError: continue
        if bruto.get('para') or resposta.le(raiz, p): continue
        if pc is False or agora - _pedido_em(p) >= ESPERA: ficou.append(p)
    return sorted(ficou, key=_pedido_em)


def _pedido_em(p):
    try: return time.mktime(time.strptime(str(p.get('em'))[:19], '%Y-%m-%d %H:%M:%S'))
    except (ValueError, TypeError): return 0


def trabalha(raiz, P):
    """A MESMA CABEÇA: começa uma vez com todos eles, espera, e fecha"""
    estado = caminho_da_cabeca.comeca(raiz, P, claude=os.environ.get('STELLA_CLAUDE') or 'claude', sessoes=os.environ.get('RUNNER_TEMP') or '/tmp/argus-nuvem')
    while vagas.RODANDO:
        time.sleep(10)
        for _, estado in caminho_da_cabeca.o_que_roda()[0]: pass
    return estado


if __name__ == '__main__': os.environ['STELLA_ONDE'] = 'nuvem'; faz()      # ESTE CORPO É O DA NUVEM (casa.na_nuvem)
