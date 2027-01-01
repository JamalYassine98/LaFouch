"""UM TRABALHO DO CLAUDINHO, NA NUVEM: o PC está desligado, e uma máquina do GitHub faz o que ele faria.

    o pedido entra no main (docs/status/pc/<id>.json), e é ele que acorda a máquina (.github/workflows/olho-nuvem.yml): nenhum relógio a acorda
    → ◇ é para ela? (trabalho_na_nuvem.py e_meu) o PC caiu: é · o PC está ligado: é dele, e ela só o ouve até ele começar; caiu antes disso? é dela · não deu para ler a marca: é, se
      ninguém começou em 6 minutos
    → a mesma cabeça do PC (caminho_da_cabeca), pagando igual: o plano primeiro, depois os créditos. A resposta diz que foi a nuvem, e o PC não a refaz

É a segunda metade da página "A NUVEM" do circuito; a primeira, a conversa, é conversa_na_nuvem."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, time
import caminho_da_cabeca, conversa_na_nuvem, cracha, escada, pedido_a_cabeca as pedido, resposta_da_cabeca as resposta, vagas

ESPERA = 6 * 60                                          # segundos: sem conseguir ler a marca, o que passa disto sem ninguém começar é porque o PC não está
OUVE = 50 * 60                                           # segundos: até quando ela ouve um PC ligado que não começa (o crachá dela vale uma hora)
DE_CADA_VEZ = 8
VIVO = ('presente', 'fora')                              # o PC está ligado: fora da conversa, ele trabalha do mesmo jeito


def e_meu():
    """◇ É PARA ELA? → True: há um trabalho que o PC não vai fazer. Ela não desperta à toa: só depois do sim é que a máquina se prepara (o programa da cabeça, o navegador)"""
    raiz, ate, antes = casa.raiz(), time.time() + OUVE, ''
    diz = lambda t: print('o Argus na nuvem: ' + t, flush=True)
    while True:
        P, pc = os_que_ninguem_comecou(raiz), conversa_na_nuvem.o_pc()
        if not P: diz('nenhum pedido à espera (o PC já começou, ou não havia)'); return False
        if pc == 'caiu' or pc is None and _ha_quanto(P[0]) >= ESPERA: diz('%d pedido(s) para mim · o PC está %s' % (len(P), 'desligado' if pc else 'sem notícia')); return True
        if time.time() > ate: diz('o PC está ligado, e ainda não começou: fica com ele'); return False
        if pc != antes: antes = pc; diz('o PC está ligado: é dele; ouço até ele começar' if pc else 'sem notícia do PC: espero')
        cracha.ouve_ao_vivo('presenca/argus/pc', prazo=30) if pc else time.sleep(30)


def faz():
    """ELA SE PREPAROU → como acabou, ou None: não havia o que fazer"""
    if not (escada.tem_login() or escada.chave_do_mes()): print('o Argus na nuvem: sem o login do plano nem a chave dos créditos no cofre'); return None
    raiz = casa.raiz(); P = [] if conversa_na_nuvem.o_pc() in VIVO else os_que_ninguem_comecou(raiz)[:DE_CADA_VEZ]
    if not P: print('o Argus na nuvem: o PC voltou, e é dele de novo'); return None
    print('o Argus na nuvem: acordo com %s' % ', '.join('%s (%s)' % (p['id'], p['papel']) for p in P), flush=True)
    try: estado = trabalha(raiz, P)
    except Exception as e: estado = 'erro: %s' % str(e)[:200]
    print('o Argus na nuvem → %s' % estado, flush=True); return estado


def os_que_ninguem_comecou(raiz):
    """os pedidos do Claudinho sem resposta nenhuma, nem a de que começou, do mais velho para o mais novo"""
    L = []
    for bruto in pedido.todos(raiz):
        try: p = pedido.valida(bruto)
        except ValueError: continue
        if not bruto.get('para') and not resposta.le(raiz, p): L.append(p)
    return sorted(L, key=_ha_quanto, reverse=True)


def _ha_quanto(p):
    """há quantos segundos ele foi pedido"""
    try: return time.time() - time.mktime(time.strptime(str(p.get('em'))[:19], '%Y-%m-%d %H:%M:%S'))
    except (ValueError, TypeError): return ESPERA


def trabalha(raiz, P):
    """A MESMA CABEÇA: começa uma vez com todos eles, espera, e fecha"""
    estado = caminho_da_cabeca.comeca(raiz, P, claude=os.environ.get('STELLA_CLAUDE') or 'claude', sessoes=os.environ.get('RUNNER_TEMP') or '/tmp/argus-nuvem')
    while vagas.RODANDO:
        time.sleep(10)
        for _, estado in caminho_da_cabeca.o_que_roda()[0]: pass
    return estado


if __name__ == '__main__':
    os.environ['STELLA_ONDE'] = 'nuvem'                  # ESTE CORPO É O DA NUVEM (casa.na_nuvem)
    if sys.argv[1:] == ['e_meu']:
        with open(os.environ.get('GITHUB_OUTPUT') or os.devnull, 'a') as saida: saida.write('meu=%s\n' % ('sim' if e_meu() else 'nao'))
    else: faz()
