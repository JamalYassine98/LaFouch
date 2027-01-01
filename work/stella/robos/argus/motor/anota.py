"""O QUE CADA CONFERIDOR ACHOU: escrito e lido num lugar só, docs/status/fila/argus-porta-<o quê>.md (o estado na 1ª linha; embaixo, cada defeito e cada aviso).

    o do app e o do site: a porta acabou → o selo vai ao GitHub, onde o robô do oficial o pede (selo.leva) → a linha vai à Fila, pelo comando do status, e daí ao main (anota)
    o do código: a conferidora escreve a dela, no mesmo molde (setor_codigo/conferidora.conta_ao_argus), e ela vai com o próximo comando do status
    → o PC recebe docs/status a cada envio → O ARGUS SABE (o_que_acharam), e conta ao dono quando ele pergunta. Só informa: não decide nada

São as caixas SELO DADO e O SENHOR FICA SABENDO da página "ARGUS" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, subprocess
import selo

R = casa.raiz()
QUEM = {'app': 'ARGUS', 'site': 'ARGUS'}   # quem roda a porta de cada setor (CLAUDE.md 1b); LF_SESSAO troca
LIMITE_MIN = {'rapida': 10, 'completa': 30, 'inteligente': 30}   # o portão demorado do dono (22/11: ~30 min); passou = aviso no resultado


# ── a porta acabou ──────────────────────────────────────────────────────────────────────────

def linha(res):
    """O estado curto (1ª linha do item) e a descrição (as etapas com falha, cada uma com o 1º item)."""
    s = 'SELO DADO' if res.get('selo') else ('SEM SELO' if res['completa'] else 'rápida')
    est = '%s · %s · %s · %d falha(s) · %s min · commit %s' % (s, res['modo'], res.get('data', ''), res['falhas'], res['minutos'], res['commit'][:9])
    if res['minutos'] > LIMITE_MIN[res['modo']]: est += ' · passou do limite de %d min' % LIMITE_MIN[res['modo']]
    d = ['- %s %s%s' % (e['estado'], e['etapa'], (' — ' + str(e['itens'][0])[:160]) if e['itens'] else '') for e in res['etapas'] if e['estado'] in ('FALHA', 'aviso')]
    return est, '\n'.join(d) or '- tudo ok'


def anota(res):
    """O SELO VAI AO GITHUB, e a linha vai à Fila. Só a porta rodada pelo comando chama isto; as provas não. No plantão do PC a linha fica na caixa: quem a anota é quem pediu"""
    chegou, diz = selo.leva(res['setor']) if res.get('selo') else (True, '')
    if os.environ.get('ARGUS_PLANTAO'): return False, 'plantão: o resultado fica na caixa, o status não é anotado daqui' + (' · ' + diz if diz else '')
    est, desc = linha(res)
    if diz: desc = '- %s %s\n%s' % ('ok' if chegou else 'FALHA', diz, desc)
    q = os.environ.get('LF_SESSAO') or QUEM[res['setor']]
    r = subprocess.run(['python3', os.path.join(R, 'tools', 'status.py'), 'fila', q, 'argus-porta-' + res['setor'], est, desc], cwd=R, capture_output=True, text=True)
    return r.returncode == 0, (diz + ' · ' if diz else '') + (r.stdout + r.stderr).strip()[-200:]


# ── O ARGUS SABE ──────────────────────────────────────────────────────────────────────────

CONFERE = {'codigo': 'o código da Stella', 'app': 'o app', 'site': 'o site'}          # o que cada conferidor confere
DEU = {'SELO DADO': 'selo dado', 'SEM SELO': 'sem selo', 'rápida': 'só a rápida, que não dá selo'}


def o_que_acharam(busca='', robo=''):
    """a última conferência do código, do app e do site → uma frase para cada uma, que se lê sozinha, separadas por " | " (é assim que o Intelecto lê o que a casa sabe); None = nenhuma
    está anotada nesta máquina"""
    L = []
    for qual, o_que in CONFERE.items():
        try: estado, *embaixo = open(os.path.join(R, 'docs', 'status', 'fila', 'argus-porta-%s.md' % qual), encoding='utf-8').read().strip().split('\n')
        except OSError: continue
        deu = estado.split(' · ')[0]; em = re.search(r'\d{4}-(\d\d)-(\d\d) (\d\d:\d\d)', estado); ruins, arrumar = ([x[8:].strip() for x in embaixo if x.startswith(c)] for c in ('- FALHA ', '- falta '))
        achou = ', com %d defeito%s: %s%s' % (len(ruins), 's' * (len(ruins) > 1), '; '.join(ruins[:3]), '; e mais %d' % (len(ruins) - 3) if len(ruins) > 3 else '') if ruins else ', sem defeito nenhum' if deu == 'SELO DADO' else ''
        L.append('%s%s: %s%s%s' % (o_que, ', conferido em %s/%s às %s' % (em[2], em[1], em[3]) if em else '', DEU.get(deu, deu), achou, '. Falta arrumar: ' + '; '.join(arrumar) if arrumar else ''))
    return ' | '.join(L) or None
