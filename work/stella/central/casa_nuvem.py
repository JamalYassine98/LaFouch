import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella
# OS O ARGUS NA NUVEM (dono 09/12: "Sim! É a mesma lógica: tudo na nuvem e o PC é o potenciador" · "Sim use o github actions"; esboço
# work/esbocos/olhos-nuvem). O MESMO pedido de sempre (docs/status/pc/<id>.json no main), a MESMA cabeça (caminho_da_cabeca: a instrução, o ramo
# pc/<papel>/<id>, a resposta) — só muda ONDE: quando o PC não pegou o pedido em ESPERA (está desligado), uma máquina do GitHub Actions
# (.github/workflows/olho-nuvem.yml) o faz pela MESMA hierarquia do PC (dono 12/12 12:13: "precisa ser uma única hierarquia"): o PLANO
# primeiro (o login do plano na nuvem = o CLAUDE_CODE_OAUTH_TOKEN do cofre da casa, feito pelo dono com `claude setup-token`) e os
# CRÉDITOS só com o plano cheio — os mesmos caminho_da_cabeca.comeca e fecha. O resultado leva onde="nuvem": o PC,
# quando volta, não toca nesse pedido. O gasto: o MESMO caderno das cotas de todos (sem teto próprio por dia; dono 13/12 20:52).
import os, time
import caminho_da_cabeca, escada, pedido_a_cabeca as pedido, resposta_da_cabeca as resposta, vagas

ESPERA = 6 * 60                                          # s: o PC olha a cada minuto; sem resultado em 6 min = o PC não está


def _em(p):
    try: return time.mktime(time.strptime(str(p.get('em'))[:19], '%Y-%m-%d %H:%M:%S'))
    except (ValueError, TypeError): return 0


ORFAO = caminho_da_cabeca.TEMPO_MAX + 10 * 60   # s: o PC dá no máximo TEMPO_MAX a um pedido; sem notícia além disso, ele caiu


def _ultimo(raiz, p):
    """a hora (época) do último registro no ramo do pedido."""
    try: return float(pedido.git(raiz, 'log', '-1', '--format=%ct', 'origin/' + resposta.ramo(p)).stdout.strip() or 0)
    except ValueError: return 0


def pc_ligado():
    """o PC está ligado? POR MOTIVO, não por relógio (dono 12/12 12:13): a presença ao vivo que o próprio PC marca (presenca/argus/pc,
    apagada sozinha quando ele cai), lida com o crachá de nuvem do Argus — a mesma lugar.rtdb do escritório. None = não deu para ler
    (sem a prova do Google para o crachá): aí, e só aí, vale a ESPERA de antes."""
    if not os.environ.get('STELLA_PROVA'): return None   # a prova do Google da conta olho-nuvem, feita pelo robô para a porta do crachá
    import lugar
    r = lugar.rtdb('argus', 'presenca/argus/pc')
    return None if r is None else bool((r or {}).get('on'))


def pendentes(raiz, agora=None, ligado=None):
    """os pedidos que o PC NÃO vai pegar: válidos, sem resultado e sem "para" — e o PC
    desligado (pela presença; sem ela, a ESPERA de antes). PC ligado = é dele: nenhum."""
    agora = agora or time.time(); out = []
    if ligado is True: return []
    for b in pedido.todos(raiz):
        try: p = pedido.valida(b)
        except ValueError: continue
        if b.get('para'): continue
        r = resposta.le(raiz, p)
        if r and not (r.get('estado') == 'rodando' and r.get('onde') != 'nuvem' and agora - _ultimo(raiz, p) >= ORFAO): continue
        # (o "rodando" do PC parado há mais de ORFAO = o PC caiu no meio — 09/12, a luz: a nuvem refaz o pedido do começo)
        if ligado is False or agora - _em(p) >= ESPERA: out.append(p)
    return sorted(out, key=_em)


def roda(raiz, P, pasta):
    """O ARGUS acorda UMA vez com o grupo P (os pedidos que esperam; dono 12/12 13:06 — os olhos são as ferramentas dele, dentro da
    mesma sessão): começa, espera, fecha — pela hierarquia única (o plano primeiro)."""
    os.environ['STELLA_ONDE'] = 'nuvem'   # (quem paga é o mesmo: o plano primeiro, depois os créditos do mês)
    estado = caminho_da_cabeca.comeca(raiz, P, claude=os.environ.get('STELLA_CLAUDE') or 'claude', sessoes=pasta)
    while vagas.RODANDO:   # é a mesma volta do PC: entrega, fecha (e segue pelos créditos, se o plano bater no limite no meio), para se passou 1 hora sem notícia
        time.sleep(10)
        for _, estado in caminho_da_cabeca.o_que_roda()[0]: pass
    return estado


def main(raiz=None, pasta=None, maximo=8):   # até 8 pedidos numa acordada (os 8 olhos)
    raiz = raiz or casa.raiz(); pasta = pasta or os.environ.get('RUNNER_TEMP') or '/tmp/argus-nuvem'
    if not (escada._plano_aqui() or caminho_da_cabeca.chave()): print('Argus na nuvem: sem o login do plano nem a chave dos créditos no cofre — nada a fazer'); return []
    feitos = []; ligado = pc_ligado()
    print('Argus na nuvem: o PC está %s' % {True: 'LIGADO (o pedido é dele)', False: 'desligado (faço eu)', None: 'sem notícia (a espera de antes)'}[ligado], flush=True)
    P = [p for p in pendentes(raiz, ligado=ligado)[:maximo] if not resposta.le(raiz, p)]
    if not P: return feitos
    print('Argus na nuvem: o Argus acorda com %d pedido(s): %s' % (len(P), ', '.join('%s (%s)' % (p['id'], p['papel']) for p in P)), flush=True)
    try: est = roda(raiz, P, pasta)
    except Exception as e: est = 'erro: %s' % str(e)[:200]
    feitos = [(p['id'], est) for p in P]
    print('Argus na nuvem: o Argus → %s' % est, flush=True)
    return feitos


if __name__ == '__main__':
    main()
