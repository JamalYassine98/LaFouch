"""O ESTUDO DA FOLHA, LIGADO OU NÃO, e quem o faz: o professor (escola/professor.py), um programa ao lado do plantão.

    o dono toca nos Controles da Stella, pede na conversa, ou a folha encheu → o estado muda (<caixa>/estudo-da-folha.json) → o plantão acorda e cuida: ◇ ligado? chama o professor
    pausado ou cancelado: o próprio professor para entre um passo e o outro, e o que já leu está marcado · acabou: o estado diz como foi

É a caixa ESTUDA A FOLHA da página "O PLANTÃO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, subprocess, time
import aviso, conta_o_estudo, saude

CONTROLE = {'inicia': 'estudando', 'continua': 'estudando', 'pausa': 'pausado', 'cancela': 'parado'}      # o que o dono toca → o estado
_PROFESSOR = {'proc': None}      # o professor que ESTE plantão ligou


def estado(CX, novo=None, por=None, **mais):
    """novo = None: só lê. → {'estado': 'estudando' | 'pausado' | 'parado', 'por': 'dono' | 'a folha encheu' | 'a escola' (terminou), 'em', 'pid' (o professor), 'resumo'}. Mudou: o plantão,
    que dorme até um aviso, acorda"""
    arq = os.path.join(CX, 'estudo-da-folha.json')
    if novo is None:
        try: return json.load(open(arq, encoding='utf-8'))
        except (OSError, ValueError): return {'estado': 'parado'}
    c = dict(mais, estado=novo, por=por, em=time.strftime('%Y-%m-%d %H:%M:%S')); saude.grava(arq, c); aviso.acorda(); return c


def pausado(CX):
    """◇ O DONO PAUSOU, ou cancelou, pelo botão ou na conversa? Só ele liga de novo. Vale para todo estudo, também os pedidos da caixa"""
    c = estado(CX); return str(c.get('por') or '').startswith('dono') and c.get('estado') in ('pausado', 'parado')


def _registro(CX): return os.path.join(CX, 'estudo-da-folha.log')


def liga_o_professor(CX):
    """um programa ao lado: a prova da escola troca a memória pela de ensaio enquanto dura, e dentro do plantão a conversa leria o ensaio"""
    return aviso.acorda_quando_sair(subprocess.Popen([sys.executable, casa.escola('professor.py')], stdout=open(_registro(CX), 'a', encoding='utf-8'), stderr=subprocess.STDOUT))


def _ainda_vive(pid):
    """◇ o professor ligado antes de o plantão recomeçar ainda trabalha? (o processo é o mesmo: ele continua filho, e morto só some depois de recolhido)"""
    try:
        if os.waitpid(int(pid), os.WNOHANG)[0]: return False
    except ChildProcessError: pass
    except (OSError, ValueError, TypeError): return False
    try: os.kill(int(pid), 0); return True
    except OSError: return False


def cuida(CX, log=print, liga=liga_o_professor):
    """a cada volta do plantão: ligado, e sem professor → chama um. Acabou → o estado diz como (o que o dono pausou ou cancelou fica como ele pôs)"""
    p, c = _PROFESSOR['proc'], estado(CX)
    if p is not None:
        if p.poll() is None: return
        _PROFESSOR['proc'] = None; conta_o_estudo.fim()
        try: fim = open(_registro(CX), encoding='utf-8').read().strip().split('\n')[-1]      # a última linha é o resultado: a conversa o lê
        except OSError: fim = ''
        log('o estudo da folha acabou (saiu %s): %s' % (p.returncode, fim[:600]))
        if c.get('estado') == 'estudando': estado(CX, 'parado', 'a escola', resumo=fim)
    elif c.get('estado') == 'estudando' and not _ainda_vive(c.get('pid')):
        conta_o_estudo.comeco('estuda', 'A folha: o professor lê e a escola prova', 'aula'); _PROFESSOR['proc'] = liga(CX); estado(CX, 'estudando', c.get('por'), pid=_PROFESSOR['proc'].pid)
        log('o estudo da folha começou (%s)' % (c.get('por') or '?'))
