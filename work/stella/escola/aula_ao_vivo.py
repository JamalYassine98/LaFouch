"""A ESCOLA CONTA: cada pergunta e cada resposta, na hora em que ela responde, para o quarto dela no app mostrar o que ela está fazendo agora.

    quem liga um estudo conta que ele começou, e que acabou (estuda): todo estudo aparece. O que tem perguntas acrescenta o detalhe (Aula)
    → um lugar só, no canal ao vivo: escola/agora = {aula, faz, materia, cad: o caderno, total, feitas, certas, fase, e a página da pergunta (pagina)}
    → a tela só mostra: a cena é a de `faz` (o app: stella-agora.js, ST_FAZ)

CONTAR NUNCA ATRAPALHA A AULA: vai por uma fila à parte, em ordem; não deu, diz uma vez, e a aula segue. O último passo fica também no PC: é por ele que o
plantão conta o fim do que parou ou caiu (fecha). Uma prova de cada vez (a_vez)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import contextlib, json, os, queue, threading, time
import cracha, materias, pagina

FAZ = ('aula', 'correcao', 'prova', 'treino', 'recuperacao', 'contas', 'ouvir')     # o que ela pode estar fazendo; fora disto a tela não mostra nada
AGORA = {'.sv': 'timestamp'}     # a hora, posta por quem recebe


def _ultimo(): return casa.pc_central('escola-agora.json')       # o último passo contado, no PC


def _grava(passo):
    try: json.dump({k: v for k, v in passo.items() if k != 'em'}, open(_ultimo(), 'w', encoding='utf-8'), ensure_ascii=False)
    except OSError: pass
    cracha.ao_vivo('escola/agora', passo)


class Aula:
    """O QUE ELA FAZ, CONTADO. Com perguntas: pergunta(q) antes, resposta(q, o que ela disse, certo?) depois. Sem perguntas: passo(feitas). E fim().
    mais = o que a prova da folha acrescenta: {aula: o que ela pergunta, e as opções · nome · rodada: 1, antes da aula, ou 2, com ela · antes: [acertou?] na 1ª}"""

    def __init__(self, materia, nome, total, log=print, grava=_grava, faz='aula', mais=None):
        mais, c = mais or {}, materias.cartao(materia)
        self.faz = c['faz'] if c['faz'] in FAZ and faz in ('aula', 'prova') else faz       # a matéria que tem a cena dela (as contas, o ouvido)
        self.e = {'aula': pagina.texto(nome), 'faz': self.faz, 'materia': pagina.texto(materia), 'cad': c['caderno'], 'total': int(total), 'feitas': 0, **{k: mais[k] for k in ('nome', 'rodada') if k in mais}}
        self.aula, self.antes, self.log, self.grava, self.calou, self.fila = mais.get('aula'), mais.get('antes'), log, grava, False, queue.Queue()
        threading.Thread(target=self._anda, daemon=True).start()

    def _anda(self):
        while True:
            passo = self.fila.get()
            try:
                if passo is not None: self.grava(passo)
            except Exception as e:
                if not self.calou: self.calou = True; self.log('ao vivo: não consegui contar a aula ao app (%s) — a aula segue igual' % str(e)[:120])
            finally: self.fila.task_done()
            if passo is None: return

    def _conta(self, fase, **mais): self.fila.put(dict(self.e, fase=fase, em=AGORA, **mais))

    def passo(self, feitas): self.e['feitas'] = int(feitas); self._conta('passo')

    def pergunta(self, q): self.e['faz'] = self.faz; self.e.setdefault('certas', 0); self._conta('pergunta', **pagina.da_pergunta(q, self.aula))

    def resposta(self, q, disse, certo, s=None):
        self.e['feitas'] += 1; self.e['certas'] = self.e.get('certas', 0) + bool(certo)
        self.e['faz'] = 'correcao' if self.faz == 'aula' and not certo else self.faz       # na aula, errou: ela lê a correção
        if self.antes: self.e['antes'] = sum(map(bool, self.antes[:self.e['feitas']]))     # quantas acertava nas mesmas perguntas
        self._conta('resposta', **pagina.da_resposta(q, disse, certo, self.aula), **({'s': round(float(s), 2)} if s else {}))

    def fim(self):
        self._conta('fim'); self.solta(); t = threading.Thread(target=self.fila.join, daemon=True); t.start(); t.join(8)      # o último recado sai, sem prender a aula

    def solta(self): self.fila.put(None)       # não há mais o que contar por aqui


def fecha(log=print):
    """O QUE ELA FAZIA ACABOU, PAROU OU CAIU: o último passo contado não foi o fim? Conta o fim, e a tela vai para o tempo livre"""
    try: passo = json.load(open(_ultimo(), encoding='utf-8'))
    except (OSError, ValueError): return
    if passo.get('fase') == 'fim': return
    try: _grava(dict({k: v for k, v in passo.items() if k in ('aula', 'faz', 'materia', 'cad', 'total', 'feitas', 'certas')}, fase='fim', em=AGORA))
    except Exception as e: log('ao vivo: não consegui contar o fim ao app (%s)' % str(e)[:120])


@contextlib.contextmanager
def a_vez(para=None, log=print):
    """UMA PROVA DE CADA VEZ: quem vai perguntar pega a vez, e a solta no fim; a outra espera. A vez é uma pasta na caixa do PC (criar uma pasta é de um só, no
    Windows e no Ubuntu), e quem a tem a toca de 15 em 15 segundos: sem toque há 1 minuto, ele caiu, e ela é de quem chegar.
    → True, ou False: mandaram parar enquanto esperava"""
    d = casa.pc_central('a-vez-da-prova'); avisou = False
    while True:
        try: os.mkdir(d); break
        except FileExistsError: pass
        except OSError: yield True; return          # sem a caixa do PC (outra máquina) não há com quem dividir
        try:
            if time.time() - os.path.getmtime(d) > 60: os.rmdir(d); continue
        except OSError: continue
        if para and para(): yield False; return
        if not avisou: avisou = True; log('outra prova está rodando: espero a vez')
        time.sleep(2)
    fim = threading.Event()
    def toca():
        while not fim.wait(15):
            try: os.utime(d)
            except OSError: pass
    threading.Thread(target=toca, daemon=True).start()
    try: yield True
    finally:
        fim.set()
        try: os.rmdir(d)
        except OSError: pass
