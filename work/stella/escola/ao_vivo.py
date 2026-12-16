import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA CONTA A AULA AO VIVO (dono 16/12 18:38–18:54; estudo: work/esbocos/mapa-unico/stella-estudando/tela/DADOS-AO-VIVO.md).
# A tela "Central Stella" do app mostra a Stella estudando: para o painel escrever a aula de VERDADE, a aula (treina.aula) conta aqui cada
# passo — a pergunta chegou · a resposta foi corrigida · a aula acabou — e este arquivo grava UM lugar no canal ao vivo do escritório
# (o mesmo da presença): escola/agora = {aula, materia, total, feitas, certas, fase, f, r, g, c, antes: {r, c}, em}.
#   f = a fala da pergunta · r = o que ela escreveu · g = o certo · c = acertou? — o GABARITO diz o que conta: r e g são os campos dele.
# Quem grava é o crachá do Argus no PC (a câmera da escola é o olho dele; central/ponte_stella.cracha, sem chave guardada).
# CONTAR NUNCA ATRAPALHA A AULA: grava numa fila à parte, em ordem; se a nuvem ou o crachá falhar, diz uma vez e a aula segue igual.
import json, queue, re, threading, time, urllib.request

LUGAR = 'escola/agora'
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


def _grava(valor):
    sys.path.insert(0, casa.central()); import ponte_stella
    u = '%s/%s.json?auth=%s' % (casa.canal_vivo(casa.ESCRITORIO), LUGAR, ponte_stella.cracha('argus'))
    urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(valor).encode(), method='PUT', headers={'Content-Type': 'application/json'}), timeout=10).read()


class Aula:
    """uma aula contada ao vivo: pergunta(q) antes de perguntar · resposta(q, f, certo) depois de corrigir · fim() no fim."""

    def __init__(self, materia, nome, total, log=print, grava=_grava):
        self.e = {'aula': _texto(nome), 'materia': _texto(materia), 'total': int(total), 'feitas': 0, 'certas': 0}
        self.antes = None; self.log = log; self.grava = grava; self.calou = False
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
        v = dict(self.e, fase=fase, em={'.sv': 'timestamp'}, **mais)
        if self.antes: v['antes'] = self.antes
        self.fila.put(v)

    def pergunta(self, q): self._conta('pergunta', f=fala(q.get('frase')))

    def resposta(self, q, f, certo):
        self.e['feitas'] += 1; self.e['certas'] += bool(certo)
        r = do_gabarito(q.get('gabarito'), f)
        self._conta('resposta', f=fala(q.get('frase')), r=r, g=do_gabarito(q.get('gabarito'), q.get('gabarito')), c=bool(certo))
        self.antes = {'r': r, 'c': bool(certo)}

    def fim(self):
        self._conta('fim'); self.fila.put(None)
        t = threading.Thread(target=self.fila.join, daemon=True); t.start(); t.join(8)   # espera o último recado sair, sem prender a aula
