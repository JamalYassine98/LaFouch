"""A RESPOSTA DA CABEÇA: o que volta de um pedido, e onde fica guardado.

    O QUE É PARA O SENHOR: a parte "PARA O DONO" do que ela escreveu; o técnico fica no registro
    ◇ mexeu no projeto? → UM RAMO SÓ DELA: o do trabalho vai ao GitHub (pc/<papel>/<id>); o da conversa fica neste PC (lf-pc/…)

O que se diz na conversa é do senhor, e o GitHub é público (dono 24/12: "e essas conversas, como podemos deixar privado?"): a resposta dela é um
arquivo desta máquina, e nunca entra num commit. São as caixas O QUE É PARA O SENHOR e UM RAMO SÓ DELA da página "A CABEÇA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # noqa: a casa da Stella: o endereço de tudo
import json, os, re
from pedido_a_cabeca import PASTA, SESSOES, git, veio_da_conversa

ACABOU = ('pronto', 'erro', 'parado')
FOTOS = os.path.join(SESSOES, 'argus', 'fotos')      # as fotos que o corpo tira e as telas que a Stella desenha: o chat as leva daqui (ARQUIVO{fotos/…}: no_lugar)


# ── UM RAMO SÓ DELA ──────────────────────────────────────────────────────────────────────────

def ramo(p): return 'pc/%s/%s' % (p['papel'].lower(), p['id'])


def guardado(raiz, p):
    """o ramo em que o trabalho deste pedido está: o do GitHub, ou o deste PC (lf-…: o que uma conversa mudou, e o corpo da nuvem). None = nenhum ainda"""
    return next((x for x in ('origin/' + ramo(p), 'lf-' + ramo(p)) if git(raiz, 'rev-parse', '-q', '--verify', x).returncode == 0), None)


def mudou_no_projeto(pasta, base):
    """◇ MEXEU NO PROJETO? quantos arquivos mudou desde o commit de partida, gravados ou não, fora a pasta do andamento. 0 = só leu"""
    feitos = set(git(pasta, 'diff', '--name-only', '%s..HEAD' % base).stdout.split()) if base else set()
    feitos |= {l[3:].strip() for l in git(pasta, 'status', '--porcelain').stdout.splitlines() if len(l) > 3}
    return len([f for f in feitos if f and not f.startswith(PASTA + '/')])


# ── onde a resposta fica, e como se lê ────────────────────────────────────────────────────────────────

def _da_conversa(pid): return os.path.join(SESSOES, 'conversas', pid + '.json')


def _no_ramo(pasta, pid): return os.path.join(pasta, PASTA, 'resultados', pid + '.json')


def le(raiz, p):
    """a resposta deste pedido até agora, ou None: ele ainda não começou. Traz o estado (rodando, pronto, erro, parado), o resumo, o motivo, o gasto"""
    try: return json.load(open(_da_conversa(p['id']), encoding='utf-8'))
    except (OSError, ValueError): pass
    de = guardado(raiz, p)
    if not de: return None
    r = git(raiz, 'show', '%s:%s/resultados/%s.json' % (de, PASTA, p['id']))
    if r.returncode and not de.startswith('lf-'): r = git(raiz, 'show', 'lf-%s:%s/resultados/%s.json' % (ramo(p), PASTA, p['id']))
    try: return json.loads(r.stdout) if r.returncode == 0 else None
    except ValueError: return None


def guarda(pasta, P, info, registro='', por=None):
    """guarda a resposta de cada pedido (por[id] = o que é só dele), e grava o trabalho no ramo de cada um: o do GitHub vai com ela; o da conversa
    fica neste PC, sem ela. Só os ramos pc/…, nunca o main"""
    os.makedirs(os.path.dirname(_no_ramo(pasta, 'x')), exist_ok=True); os.makedirs(os.path.dirname(_da_conversa('x')), exist_ok=True)
    conversa = any(veio_da_conversa(p) for p in P)
    for p in P:
        json.dump(dict(info, id=p['id'], papel=p['papel'], quem=p.get('quem'), ramo=ramo(p), pedido_em=p.get('em'), **((por or {}).get(p['id']) or {})),
                  open(_da_conversa(p['id']) if veio_da_conversa(p) else _no_ramo(pasta, p['id']), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        if registro and not conversa: open(_no_ramo(pasta, p['id'])[:-5] + '.log', 'w', encoding='utf-8').write(registro[-60000:])   # (o registro é o da conversa inteira: com uma fala do dono no meio, não sai daqui)
    git(pasta, 'add', '-A', '--', '.', *[':(exclude)%s/resultados/%s*' % (PASTA, p['id']) for p in P if veio_da_conversa(p)])
    git(pasta, '-c', 'user.name=Argus PC', '-c', 'user.email=argus-pc@lafouch', 'commit', '-qm', 'Argus %s · %s · %s' % ('NUVEM' if info.get('onde') == 'nuvem' else 'PC', ' '.join(p['id'] for p in P), info['estado']))
    for p in P: git(pasta, 'update-ref', 'refs/heads/lf-' + ramo(p), 'HEAD') if veio_da_conversa(p) else git(pasta, 'push', '-q', '-f', 'origin', 'HEAD:refs/heads/' + ramo(p))


def soma_o_gasto(pasta, P, gasto, info):
    """os que já tinham sido respondidos (cada um sai assim que fica pronto) ganham o gasto da conversa, que só se sabe no fim. Nada mais deles muda"""
    ja = {}
    for p in P:
        try: antes = json.load(open(_da_conversa(p['id']) if veio_da_conversa(p) else _no_ramo(pasta, p['id']), encoding='utf-8'))
        except (OSError, ValueError): continue
        ja[p['id']] = dict({k: v for k, v in antes.items() if k not in ('id', 'papel', 'quem', 'ramo', 'pedido_em')}, **gasto)   # (esses cinco, quem escreve é guarda)
    if ja: guarda(pasta, [p for p in P if p['id'] in ja], {'estado': info['estado'], 'onde': info.get('onde')}, '', ja)


def no_lugar(pid, nome):
    """o arquivo que ela fez (ou a foto que o corpo tirou: fica na do Argus), na pasta da vaga em que respondeu → o endereço, ou None: fora dela não vale"""
    try: vaga = json.load(open(_da_conversa(pid), encoding='utf-8')).get('lugar')
    except (OSError, ValueError): vaga = None
    for pasta in dict.fromkeys(os.path.realpath(os.path.join(SESSOES, x)) for x in (vaga or 'argus', 'argus')):
        arq = os.path.realpath(os.path.join(pasta, str(nome).strip().strip('"\'')))
        if arq.startswith(pasta + os.sep) and os.path.isfile(arq): return arq


# ── O QUE É PARA O SENHOR ────────────────────────────────────────────────────────────────────────

def para_o_dono(resumo):
    """a parte "PARA O DONO: …" do que ela escreveu, sem o "— TÉCNICO: …" (fica no registro). Sem a marca, o texto inteiro"""
    resumo = str(resumo or ''); m = re.search(r'PARA O DONO:\s*(.+?)(?:\s+—\s+TÉCNICO:|$)', resumo, re.S)
    return (m.group(1) if m else resumo).strip().strip('"')


def ao_dono(frase):
    """"senhor" uma vez por fala: a que já o chama assim vai como está; a que não, ganha o "Senhor, " na frente"""
    frase = str(frase or '').strip()
    return frase if re.search(r'\bsenhor\b', frase, re.I) else 'Senhor, ' + frase[:1].lower() + frase[1:]


def como_acabou(r):
    """o que o Argus diz quando o trabalho dele acaba: pronto, parado pelo dono, ou não terminou, com o motivo"""
    if r.get('estado') == 'pronto': return ao_dono(para_o_dono(r.get('resumo')))
    if r.get('estado') == 'parado' and not r.get('motivo'): return 'Parei, senhor.'
    return ao_dono('não consegui terminar: %s' % str(r.get('motivo') or r.get('resumo') or r.get('estado'))[:300])


def quem_faz(sessao):
    """como o Argus diz ao dono quem está fazendo"""
    return 'a minha sessão' if sessao == 'ARGUS' else 'um olho meu'
