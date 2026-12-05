# ARGUS · A RODADA (melhorias do Argus, parte 1, aprovada pelo dono 05/12 14:20): um lugar só, para o app e o site, que
#  1 registra cada etapa (antes era o _etapa, escrito duas vezes — uma em cada porta);
#  2 ANOTA NA HORA: cada etapa vai para o resultado da rodada assim que termina (antes só no fim — 02 e 03/12 a rodada caiu no
#    último passo e levou junto a lista de 26 minutos de trabalho; o resultado ficou vazio);
#  3 NUNCA CAI NO MEIO: um bloco que quebra vira FALHA com o motivo e a rodada segue até o fim;
#  4 O ENFEITE NÃO DERRUBA: foto e vídeo do relatório que não saem viram aviso ("não feito: …"), nunca queda.
# Prova: work/stella/robos/argus/provas/parteM1_rodada.py
import os, json, time, traceback
from contextlib import contextmanager


class Rodada:
    def __init__(self, setor, modo, pasta='/tmp/argus'):
        self.setor, self.modo, self.E, self.nao_feitos = setor, modo, [], []
        self.t0 = self._rel = time.time()
        self.arq = os.path.join(pasta, 'porta_%s.json' % setor)
        os.makedirs(pasta, exist_ok=True)
        if os.path.exists(self.arq): os.remove(self.arq)   # o resultado de uma rodada velha nunca conta como desta

    def etapa(self, nome, estado, itens=()):
        """registra a etapa, mostra a linha e GRAVA na hora (quanto levou, para a demora se ver sem achismo — dono 02/12 15:56)."""
        agora = time.time(); mi = round((agora - self._rel) / 60, 1); self._rel = agora
        self.E.append({'etapa': nome, 'estado': estado, 'itens': list(itens), 'min': mi})
        print(('%-14s' % estado) + nome + ('  (%d)' % len(itens) if itens else '') + '  · %s min' % mi, flush=True)
        self.grava()

    def falhas(self): return [e for e in self.E if e['estado'] == 'FALHA']

    def grava(self, final=None):
        """o resultado da rodada no disco: parcial a cada etapa; final (com o selo) no fim. Troca de uma vez (nunca pela metade)."""
        r = final or {'setor': self.setor, 'modo': self.modo, 'parcial': True, 'etapas': self.E, 'falhas': len(self.falhas()),
                      'minutos': round((time.time() - self.t0) / 60, 1),
                      'resumo': '%d etapas até aqui, %d com falha (a rodada ainda não terminou)' % (len(self.E), len(self.falhas()))}
        tmp = self.arq + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f: json.dump(r, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.arq)

    @contextmanager
    def bloco(self, nome):
        """um bloco da rodada: se quebrar, vira FALHA com o motivo (e onde) e a rodada SEGUE com o que vem depois."""
        try: yield
        except Exception as e:
            ult = self.E[-1]['etapa'] if self.E else 'o começo'
            onde = traceback.extract_tb(e.__traceback__)[-1]
            self.etapa(nome, 'FALHA', ['quebrou depois de "%s": %s: %s' % (ult, type(e).__name__, str(e)[:300]),
                                       'onde: %s:%d (%s)' % (os.path.basename(onde.filename), onde.lineno, onde.name),
                                       'o que vinha depois neste bloco não rodou (rode de novo: a fila continua de onde parou)'])

    def enfeite(self, nome, f, *a, padrao=None, **k):
        """foto ou vídeo do relatório: ajuda a ver, nunca decide. Não saiu = anotado como 'não feito' (aviso), a rodada segue."""
        try: return f(*a, **k)
        except Exception as e:
            self.nao_feitos.append('%s: não feito — %s: %s' % (nome, type(e).__name__, str(e)[:200])); return padrao

    def fecha_enfeites(self):
        if self.nao_feitos: self.etapa('relatório: o que não foi feito (enfeite, não trava)', 'aviso', self.nao_feitos)
