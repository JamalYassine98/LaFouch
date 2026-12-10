import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O CICLO DO CÉREBRO DA STELLA (08/12 — a última peça do cérebro "praticamente final"; o dono: "quanto antes, melhor"). O plantão do PC
# chama passo() a cada volta (ele já bate a cada 10 s; o ciclo só age de PERÍODO em período). Num passo, na ordem:
#   1 · A LISTA: o que ela não sabe nasce dos casos (estudo.lista — o ruim, a resposta repetida, o "não sei").
#   2 · O TITAN: a conferência da semana (cotas.semanal — uma pendência por semana) e a sobra do mês (cotas.sobra_estudo — pergunta ao
#       dono; esquecido e sem pendências, libera).
#   3 · O ESTUDO: se PODE estudar agora (a hora do estudo, o dono parado, ninguém usando a placa) — algumas rodadas das faixas abertas
#       (estudo.estuda com estudo.faz), guardando a fila; o dono chamou = para.
# Tudo o que decide é injetável (a prova troca); nada aqui gasta sem passar pelas cotas. QUEM CHAMA: o plantão do PC (central/plantao.py
# estudo_sozinho, numa linha ao lado — o plantão nunca espera o estudo), com as funções de verdade (central/dono.py, a placa, as cotas).
# Prova: work/stella/provas/prova_ciclo.py
import os, time, datetime
sys.path.insert(0, casa.cerebro()); import cotas, estudo

PERIODO = 30 * 60          # o ciclo age no máximo a cada 30 min (o plantão chama mais vezes; o resto é ignorado)
NOITE = (0, 7)             # a hora do estudo grande: da meia-noite às 7 (hora do PC); de dia, só a SOBRA que o dono liberou
RODADAS = 6                # rodadas por passo (cada rodada = um item por faixa aberta): o estudo é em passos pequenos que guardam onde pararam
_ULTIMO = [0.0]


def hora_do_estudo(agora=None, liberado=False):
    """de noite, sempre; de dia, só com a sobra liberada (o dono disse sim, ou esqueceu e as pendências acabaram)."""
    h = datetime.datetime.fromtimestamp(agora or time.time()).hour
    return NOITE[0] <= h < NOITE[1] or liberado


def memoria_do_dia(agora=None, pensa=None):
    """(f) a camada do DIA: o resumo de ONTEM (com link para o bruto em cada linha; o que o resumo esquecer entra inteiro), uma vez só."""
    sys.path.insert(0, casa.memoria()); import camadas, escada
    d = datetime.date.fromtimestamp((agora or time.time()) - 86400); data = d.strftime('%d/%m/%Y')
    if os.path.exists(os.path.join(camadas.PASTA, 'dia-%s.md' % d.isoformat())): return 'o dia %s já está resumido' % data
    pen = pensa or (lambda p: escada.pensa(p, (), ordem=escada.CONVERSA, aceita=lambda j: bool(j.get('topicos')), prazo=120)['resposta'])
    texto, faltam = camadas.resume_dia(data, pen)
    if not texto: return 'o dia %s não tem decisões no bruto' % data
    camadas.grava_dia(data, texto); return 'o dia %s resumido (%d linhas entraram inteiras)' % (data, len(faltam))


def passo(agora=None, dono_ocupado=lambda: False, placa_ocupada=lambda: False, pendencias_do_dono=lambda: 0,
          resposta_sobra=lambda: (None, None, 0), fazer=None, pc=None, forca=False):
    """UMA volta do ciclo. Volta o que fez (para o registro e a prova)."""
    agora = agora or time.time(); feito = {'agiu': False}
    if not forca and agora - _ULTIMO[0] < PERIODO: return feito
    _ULTIMO[0] = agora; feito['agiu'] = True
    fila = estudo.le(); feito['novos'] = estudo.lista(fila)                                           # 1 · a lista
    try:
        import placar; feito['exercicios'] = sum(placar.exercicios(fila, r) for r in ('argus',))   # B6: a habilidade fraca vira exercício
    except Exception as e: feito['exercicios'] = 'erro: %s' % str(e)[:80]
    estudo.grava(fila)
    try: import aprende; feito['livros'] = aprende.le_livros()                                         # os livros (as páginas com ofício) → lições da memória, uma vez
    except Exception as e: feito['livros'] = 'erro: %s' % str(e)[:80]
    try: feito['memoria'] = memoria_do_dia(agora)                                                     # (f) o resumo de ontem, com link
    except Exception as e: feito['memoria'] = 'erro: %s' % str(e)[:80]
    cotas.semanal(agora)                                                                                # 2 · o Titan
    dono, ultimo, esperou = resposta_sobra()
    s = cotas.sobra_estudo(agora, pendencias_do_dono(), dono, ultimo, esperou); feito['sobra'] = s
    liberado = s.get('pode', 0) > 0
    if dono_ocupado() or placa_ocupada(): feito['estudo'] = 'esperando: o dono ou a placa estão ocupados'; return feito
    if not hora_do_estudo(agora, liberado): feito['estudo'] = 'fora da hora do estudo (de dia, só com a sobra liberada)'; return feito
    r = estudo.estuda(fazer or estudo.faz, agora, tudo=False, pc=pc, dono_chamou=lambda: dono_ocupado() or placa_ocupada(), rodadas=RODADAS,
                      pagos=s.get('pode', 0))   # 3 · o estudo — o Claude só com a sobra que o dono liberou; de noite sem ela, só o grátis
    feito['estudo'] = r['fim']; return feito
