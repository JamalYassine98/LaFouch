import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O NOME DESTE ARQUIVO é aula_ao_vivo (19/12): até aí chamava-se ao_vivo.py, o MESMO nome da porta do laboratório (robos/argus/setor_app/
# ao_vivo.py, a SalaNuvem). Desde 18/12 13:44 o plantão importava ESTE (central/estuda.conta_o_comeco) e o Argus, no mesmo programa, pedia
# `import ao_vivo` para entrar na mesa e recebia este — "module 'ao_vivo' has no attribute 'SalaNuvem'", de 30 em 30 s: a mesa abria no
# celular do dono e ninguém entrava. Dois arquivos da casa nunca levam o mesmo nome de módulo.
# A ESCOLA CONTA A AULA AO VIVO (dono 16/12 18:38–18:54; estudo: work/esbocos/mapa-unico/stella-estudando/tela/DADOS-AO-VIVO.md).
# A tela "Central Stella" do app mostra a Stella estudando: para o painel escrever a aula de VERDADE, a aula (treina.aula) conta aqui cada
# passo — a pergunta chegou · a resposta foi corrigida · a aula acabou — e este arquivo grava UM lugar no canal ao vivo do escritório
# (o mesmo da presença): escola/agora = {aula, faz, materia, total, feitas, certas, fase, f, r, g, c, em}.
# UMA LÓGICA SÓ (dono 17/12 14:56, aprovado 15:08: "literalmente mostrar o que ela ta fazendo agora"): QUEM FAZ DIZ O QUE FAZ — `faz`
# (aula · correcao · prova · treino · recuperacao · contas; a tabela da tela: src/familias/stella-agora.js ST_FAZ) — e a tela só mostra.
# O COMEÇO E O FIM SÃO DE QUEM LIGA (dono 18/12: "pq não é automático?"): o plantão conta que um estudo começou (central/estuda.conta_o_comeco) e que
# acabou (conta_o_fim) — TODO estudo aparece, sem o programa dele lembrar de nada; o programa que tem perguntas só acrescenta o detalhe (Aula).
# O último passo fica também no PC (AGORA, abaixo): o plantão, que não lê a nuvem, diz o FIM do que parou ou caiu (fecha).
#   f = a fala da pergunta · r = o que ela escreveu · g = o certo · c = acertou? — o GABARITO diz o que conta: r e g são os campos dele.
# Quem grava é o crachá do Argus no PC (a câmera da escola é o olho dele; central/ponte_stella.cracha, sem chave guardada).
# CONTAR NUNCA ATRAPALHA A AULA: grava numa fila à parte, em ordem; se a nuvem ou o crachá falhar, diz uma vez e a aula segue igual.
import glob, json, os, queue, re, threading, time, urllib.request

LUGAR = 'escola/agora'
FAZ = ('aula', 'correcao', 'prova', 'treino', 'recuperacao', 'contas')   # o que ela pode estar fazendo: as linhas da tabela da tela (ST_FAZ); fora delas a tela não mostra nada
# O BOLETIM (dono 17/12 17:26–17:44, aprovado: "no final de todo o estudo o boletim"): escola/boletim = [{n: a matéria, v: a nota}]. Não é um
# caderno novo: é a LEITURA do que a escola já guarda — as matérias são as PASTAS dela (escola/intelecto/base/<matéria>/, cada uma com o seu
# MATERIA.txt: o nome na 1ª linha, o lugar no boletim na 2ª) e as notas, um arquivo por prova de aula feita (treina.aula, na pasta do candidato).
# MATÉRIA NOVA ENTRA SOZINHA (dono 17/12 17:57–17:58): criou a pasta, ela fez a prova, aparece — sem o MATERIA.txt, com o nome da pasta, no fim.
BOLETIM = 'escola/boletim'
TETO = 200   # letras por texto (a regra da nuvem recusa mais)


def _texto(v):
    if isinstance(v, (list, tuple)): v = ', '.join(str(x) for x in v)
    return re.sub(r'\s+', ' ', str('' if v is None else v)).strip()[:TETO]


def fala(frase):
    """a fala que vai ao painel: a linha 'Fala:' ou a última do cliente; sem elas, a primeira linha da pergunta."""
    L = [l.strip() for l in str(frase or '').split('\n') if l.strip()]
    for marca in ('Fala:', 'cliente:'):
        achou = [l[len(marca):] for l in L if l.startswith(marca)]
        if achou: return _texto(achou[-1])
    return _texto(L[0] if L else '')


def do_gabarito(gabarito, de):
    """os campos que o gabarito corrige, lidos em `de` (a resposta dela ou o próprio gabarito); o '*' (basta dizer algo) não é um certo a mostrar."""
    return _texto(' · '.join(_texto(de.get(k)) for k, v in (gabarito or {}).items() if v != '*' and isinstance(de, dict)))


def _agora(): return os.path.join(casa.pc_central(), 'escola-agora.json')   # o último passo contado, no PC


def _poe(lugar, valor):
    sys.path.insert(0, casa.central()); import ponte_stella
    u = '%s/%s.json?auth=%s' % (casa.canal_vivo(casa.ESCRITORIO), lugar, ponte_stella.cracha('argus'))
    urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(valor).encode(), method='PUT', headers={'Content-Type': 'application/json'}), timeout=10).read()


def _grava(valor):
    try: json.dump({k: v for k, v in valor.items() if k != 'em'}, open(_agora(), 'w', encoding='utf-8'), ensure_ascii=False)
    except OSError: pass
    _poe(LUGAR, valor)


def provas(pasta=None):
    """as PROVAS DE AULA FEITAS, da mais nova para a mais velha → (a matéria, o arquivo da aula, a nota, o caminho do resultado): só as de 50
    perguntas ou mais (o arquivo do resultado em `pasta`: os candidatos da escola do PC). Um lugar só: o boletim e a nota da prova pedida pela
    conversa (central/estuda.nota) leem por aqui."""
    pasta = pasta or casa.pc_escola('candidatos', '*', materia='intelecto')
    for a in sorted(glob.glob(os.path.join(pasta, 'aula-*.json')), key=os.path.getmtime, reverse=True):
        try: c = open(a, encoding='utf-8').read(3000)   # o cabeçalho do resultado (a matéria, o arquivo da aula, as perguntas, a nota): as linhas da prova vêm depois e não são lidas
        except OSError: continue
        d = {k: (re.search(r'"%s": ("[^"]*"|[\d.]+)' % re.escape(k), c) or [None, 'null'])[1] for k in ('materia', 'arquivo', 'perguntas', 'tudo_certo_%')}
        try: d = {k: json.loads(v) for k, v in d.items()}
        except ValueError: continue
        if isinstance(d['tudo_certo_%'], (int, float)) and (d['perguntas'] or 0) >= 50: yield d['materia'], d['arquivo'], d['tudo_certo_%'], a


def boletim(pasta=None, aulas=None):
    """a última nota de cada matéria → [{n, v}]: de cada AULA que a matéria tem hoje (escola/intelecto/base/<matéria>/NN-*.json), a prova mais
    nova que ela fez (50 perguntas ou mais; o arquivo do resultado em `pasta`: os candidatos da escola do PC); a nota da matéria é a média das
    aulas dela. Matéria sem prova feita não entra. A ordem: o lugar que a matéria diz (MATERIA.txt); sem ele, depois das outras, pelo nome."""
    aulas = aulas or casa.escola('intelecto', 'base'); N = {}
    for m, arq, nota_, _ in provas(pasta): N.setdefault((m, arq), nota_)   # da mais nova para a mais velha: a primeira de cada aula vale
    B = []
    for d in sorted(x for x in glob.glob(os.path.join(aulas, '*')) if os.path.isdir(x)):
        m = os.path.basename(d); v = [N[(m, os.path.basename(x))] for x in sorted(glob.glob(os.path.join(d, '*.json'))) if (m, os.path.basename(x)) in N]
        try: L = [l.strip() for l in open(os.path.join(d, 'MATERIA.txt'), encoding='utf-8').read().split('\n') if l.strip()]
        except OSError: L = []
        if v: B.append((int(L[1]) if len(L) > 1 and L[1].isdigit() else 999, (L[0] if L else m)[:40], round(sum(v) / len(v))))
    return [{'n': n, 'v': v} for _, n, v in sorted(B)]


def conta_boletim(log=print, poe=_poe):
    """o estudo acabou: o boletim vai ao app (o plantão chama junto com o fim — central/estuda.conta_o_fim)"""
    try: B = boletim(); poe(BOLETIM, B); return B
    except Exception as x: log('ao vivo: não consegui contar o boletim ao app (%s)' % str(x)[:120]); return None


def fecha(log=print, grava=_grava):
    """O QUE ELA FAZIA ACABOU, PAROU OU CAIU (dono 17/12 00:48 e 15:08): o plantão chama quando um estudo termina, de qualquer jeito
    (central/estuda._fecha e arruma) — se o último passo contado não foi o fim, conta o fim: a tela vai para o tempo livre."""
    try: v = json.load(open(_agora(), encoding='utf-8'))
    except (OSError, ValueError): return False
    if v.get('fase') == 'fim': return False
    try: grava(dict({k: x for k, x in v.items() if k in ('aula', 'faz', 'materia', 'total', 'feitas', 'certas')}, fase='fim', em={'.sv': 'timestamp'})); return True
    except Exception as x: log('ao vivo: não consegui contar o fim ao app (%s)' % str(x)[:120]); return False


class Aula:
    """o que ela faz, contado ao vivo. Com perguntas (faz='aula' | 'prova' | …): pergunta(q) antes de perguntar · resposta(q, f, certo) depois
    de corrigir — o quadro escreve a pergunta de verdade (dono 17/12 16:34: na prova "o quadro não atualiza"); na AULA, errou = ela lê a
    correção. Sem perguntas (faz='treino'): passo(feitas) a cada passo. fim() no fim."""

    def __init__(self, materia, nome, total, log=print, grava=_grava, faz='aula'):
        self.faz = faz; self.e = {'aula': _texto(nome), 'faz': faz, 'materia': _texto(materia), 'total': int(total), 'feitas': 0}
        self.log = log; self.grava = grava; self.calou = False
        self.fila = queue.Queue(); threading.Thread(target=self._anda, daemon=True).start()

    def _anda(self):
        while True:
            v = self.fila.get()
            try:
                if v is not None: self.grava(v)
            except Exception as x:
                if not self.calou: self.calou = True; self.log('ao vivo: não consegui contar a aula ao app (%s) — a aula segue igual' % str(x)[:120])
            finally: self.fila.task_done()
            if v is None: return

    def _conta(self, fase, **mais):
        self.fila.put(dict(self.e, fase=fase, em={'.sv': 'timestamp'}, **mais))

    def pergunta(self, q): self.e['faz'] = self.faz; self.e.setdefault('certas', 0); self._conta('pergunta', f=fala(q.get('frase')))

    def passo(self, feitas): self.e['feitas'] = int(feitas); self._conta('passo')

    def resposta(self, q, f, certo):
        self.e['feitas'] += 1; self.e['certas'] = self.e.get('certas', 0) + bool(certo)
        self.e['faz'] = 'correcao' if self.faz == 'aula' and not certo else self.faz   # na aula, errou: ela lê a correção (dono 16/12 22:26)
        self._conta('resposta', f=fala(q.get('frase')), r=do_gabarito(q.get('gabarito'), f), g=do_gabarito(q.get('gabarito'), q.get('gabarito')), c=bool(certo))

    def fim(self):
        self._conta('fim'); self.fila.put(None)
        t = threading.Thread(target=self.fila.join, daemon=True); t.start(); t.join(8)   # espera o último recado sair, sem prender a aula


if __name__ == '__main__':   # python3 aula_ao_vivo.py boletim: conta o boletim de agora ao app (a primeira vez; depois o plantão conta a cada estudo que acaba)
    if sys.argv[1:] == ['boletim']: print(conta_boletim())
