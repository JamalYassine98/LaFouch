import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella
# OS O ARGUS NA NUVEM (dono 09/12: "Sim! É a mesma lógica: tudo na nuvem e o PC é o potenciador" · "Sim use o github actions"; esboço
# work/esbocos/olhos-nuvem). O MESMO pedido de sempre (docs/status/pc/<id>.json no main), o MESMO trabalho.py (a instrução, o ramo
# pc/<papel>/<id>, o resumo) — só muda ONDE: quando o PC não pegou o pedido em ESPERA (está desligado), uma máquina do GitHub Actions
# (.github/workflows/olho-nuvem.yml) o faz pela MESMA hierarquia do PC (dono 12/12 12:13: "precisa ser uma única hierarquia"): o PLANO
# primeiro (o login do plano na nuvem = o CLAUDE_CODE_OAUTH_TOKEN do cofre da casa, feito pelo dono com `claude setup-token`) e os
# CRÉDITOS só com o plano cheio — a mesma trabalho.conta/_fecha. O resultado leva onde="nuvem": o PC,
# quando volta, não toca nesse pedido. Teto: o gasto de HOJE do Argus na nuvem (somado dos resultados nos ramos) até TETO_USD.
import os, time, json, subprocess
sys.path.insert(0, casa.central()); import trabalho as T

ESPERA = 6 * 60                                          # s: o PC olha a cada minuto; sem resultado em 6 min = o PC não está
TETO_USD = float(os.environ.get('OLHO_NUVEM_TETO_USD') or 70)   # por dia, do Argus na nuvem (o dono muda na variável do robô; 10 → 70: dono 11/12 22:20, A COLHEITA)


def _em(p):
    try: return time.mktime(time.strptime(str(p.get('em'))[:19], '%Y-%m-%d %H:%M:%S'))
    except (ValueError, TypeError): return 0


def gasto_hoje(raiz):
    """o que o Argus na nuvem gastaram HOJE (UTC), somado dos resultados nos ramos pc/* (a máquina do GitHub não guarda nada)."""
    dia, t = '-%s-' % time.strftime('%m%d', time.gmtime()), 0.0
    for r in T._g(raiz, 'for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/pc').stdout.split():
        pid = r.rsplit('/', 1)[-1]
        if dia not in pid: continue   # o id já traz o dia (esboco-1209-…): só os de hoje
        try: j = json.loads(T._g(raiz, 'show', '%s:%s/resultados/%s.json' % (r, T.PASTA, pid)).stdout)
        except ValueError: continue
        if j.get('onde') == 'nuvem': t += float(j.get('custo_usd') or 0)
    return t


ORFAO = (T.TEMPO_MAX // 60 + 10) * 60   # s: o PC dá no máximo TEMPO_MAX a um pedido; sem notícia além disso, ele caiu


def _ultimo(raiz, p):
    """a hora (época) do último registro no ramo do pedido."""
    try: return float(T._g(raiz, 'log', '-1', '--format=%ct', 'origin/' + T.ramo(p)).stdout.strip() or 0)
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
    """os pedidos que o PC NÃO vai pegar: válidos, sem resultado, sem "para", nem da mesa (o olho na mesa precisa da chave do PC) — e o PC
    desligado (pela presença; sem ela, a ESPERA de antes). PC ligado = é dele: nenhum."""
    agora = agora or time.time(); out = []
    if ligado is True: return []
    for b in T.pedidos(raiz):
        try: p = T.valida(b)
        except ValueError: continue
        if b.get('para') or str(p.get('quem') or '').startswith('mesa'): continue
        r = T.resultado(raiz, p)
        if r and not (r.get('estado') == 'rodando' and r.get('onde') != 'nuvem' and agora - _ultimo(raiz, p) >= ORFAO): continue
        # (o "rodando" do PC parado há mais de ORFAO = o PC caiu no meio — 09/12, a luz: a nuvem refaz o pedido do começo)
        if ligado is False or agora - _em(p) >= ESPERA: out.append(p)
    return sorted(out, key=_em)


def roda(raiz, P, pasta):
    """O ARGUS acorda UMA vez com o grupo P (os pedidos que esperam; dono 12/12 13:06 — os olhos são as ferramentas dele, dentro da
    mesma sessão): começa, espera, fecha — pela hierarquia única (o plano primeiro)."""
    P = P if isinstance(P, list) else [P]; p = P[0]
    os.environ['STELLA_ONDE'] = 'nuvem'   # (a conta é a do PC: trabalho.conta — o plano primeiro; o teto dos créditos é o da nuvem)
    T.teto_hoje = lambda *a, **k: TETO_USD; T.gasto_hoje = lambda *a, **k: gasto_hoje(raiz)
    est = T.comeca(raiz, P, claude=os.environ.get('STELLA_CLAUDE') or 'claude', pasta_sessoes=pasta)
    if est != 'rodando': return est
    t0 = time.time()
    while T._RODANDO[p['id']]['proc'].poll() is None:
        T.acompanha(p['id'])   # cada pedido sai assim que o Argus escreve a linha dele; todos entregues = a entrada fecha e ele sai
        if time.time() - T._RODANDO[p['id']].get('ultimo', t0) > T.TEMPO_MAX: T.para(p['id'], 'passou de %d min sem notícia' % (T.TEMPO_MAX // 60)); return 'parado'
        time.sleep(10)
    est = T._fecha(p['id'])
    while est == 'rodando' and T.rodando(p['id']):   # o plano bateu no limite no meio: o MESMO trabalho segue pelos créditos (trabalho._fecha)
        time.sleep(10); k = T._grupo(p['id']) or p['id']; T.acompanha(k)
        if T._RODANDO[k]['proc'].poll() is not None: est = T._fecha(k)
    return est


def main(raiz=None, pasta=None, maximo=8):   # até 8 pedidos numa acordada (os 8 olhos)
    raiz = raiz or casa.raiz(); pasta = pasta or os.environ.get('RUNNER_TEMP') or '/tmp/argus-nuvem'
    if not (T.E._plano_aqui() or T._chave()): print('Argus na nuvem: sem o login do plano nem a chave dos créditos no cofre — nada a fazer'); return []
    feitos = []; ligado = pc_ligado()
    print('Argus na nuvem: o PC está %s' % {True: 'LIGADO (o pedido é dele)', False: 'desligado (faço eu)', None: 'sem notícia (a espera de antes)'}[ligado], flush=True)
    P = [p for p in pendentes(raiz, ligado=ligado)[:maximo] if not T.resultado(raiz, p)]
    if not P: return feitos
    if gasto_hoje(raiz) >= TETO_USD: print('Argus na nuvem: o teto de hoje dos créditos (US$ %.2f) foi atingido — a vez espera' % TETO_USD); return feitos
    print('Argus na nuvem: o Argus acorda com %d pedido(s): %s' % (len(P), ', '.join('%s (%s)' % (p['id'], p['papel']) for p in P)), flush=True)
    try: est = roda(raiz, P, pasta)
    except Exception as e: est = 'erro: %s' % str(e)[:200]
    feitos = [(p['id'], est) for p in P]
    print('Argus na nuvem: o Argus → %s' % est, flush=True)
    return feitos


if __name__ == '__main__':
    main()
