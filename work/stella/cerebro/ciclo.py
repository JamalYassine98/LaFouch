import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O CICLO DO CÉREBRO DA STELLA (08/12 — a última peça do cérebro "praticamente final"; o dono: "quanto antes, melhor"). O plantão do PC
# chama passo() a cada volta (ele já bate a cada 10 s; o ciclo só age de PERÍODO em período). Num passo, na ordem:
#   1 · (a LISTA do que ela não sabe e os LIVROS saíram do período em 10/12: rodam por MOTIVO — motivos(), abaixo)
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


# POR MOTIVO, NÃO POR TEMPO (dono 10/12 12:20: "por que por tempo e não por lógica?" — o intervalo de 30 min não protege cota nenhuma,
# quem protege são as cotas; ele só fazia tudo esperar até meia hora sem razão). Cada coisa LEVE do cérebro roda quando o MOTIVO dela
# acontece — o plantão chama motivos() a cada batida, e ela só age se o estado mudou:
#   · OS LIVROS (aprende.le_livros): quando um livro mudou no disco (o código novo chegou) — e uma vez quando o corpo nasce;
#   · A LISTA do que ela não sabe (estudo.lista) e os exercícios (placar): quando há CASO novo (uma conversa acabou de ser guardada).
# O que é de fato sobre tempo continua no passo(): o resumo de ontem (o dia virou), o Titan (a semana virou) e a hora do estudo.
# FALTA (as próximas linhas da tabela aprovada): o resumo, o Titan e o estudo também saírem do período.
_VISTO = {}      # motivo → a marca do estado já atendido
_DEPOIS = {}     # motivo → quando tentar de novo (falhou: sem internet) — não martela a cada batida
TENTA_DE_NOVO = 60
LIVROS = None     # a pasta dos livros (a prova troca); None = work/stella/conhecimentos


def _marca_livros():
    import glob
    return tuple((os.path.basename(p), os.path.getsize(p), int(os.path.getmtime(p))) for p in sorted(glob.glob(os.path.join(LIVROS or casa.stella('conhecimentos'), '*.md'))))


def _marca_casos():
    import aprende
    try: st = os.stat(aprende.pasta('casos.jsonl')); return (st.st_size, int(st.st_mtime))
    except OSError: return None


def _livros():
    import aprende; r = aprende.le_livros(LIVROS); return r if r['novas'] or r['sairam'] else None


def _lista():
    fila = estudo.le(); r = {'novos': estudo.lista(fila)}
    try:
        import placar; r['exercicios'] = sum(placar.exercicios(fila, x) for x in ('argus',))   # B6: a habilidade fraca vira exercício
    except Exception as e: r['exercicios'] = 'erro: %s' % str(e)[:80]
    if r['novos'] or r['exercicios']: estudo.grava(fila)
    return r if r['novos'] or (r['exercicios'] and not isinstance(r['exercicios'], str)) else None


MOTIVOS = (('livros', _marca_livros, _livros), ('casos', _marca_casos, _lista))


def motivos(agora=None, quais=MOTIVOS):
    """uma batida: para cada motivo, se o estado mudou desde a última vez, reage. Volta só o que de fato fez ({} = nada mudou)."""
    agora = agora or time.time(); feito = {}
    for nome, marca, reage in quais:
        try: m = marca()
        except Exception: continue
        if m == _VISTO.get(nome, ()) or agora < _DEPOIS.get(nome, 0): continue
        try: r = reage(); _VISTO[nome] = m; _DEPOIS.pop(nome, None)
        except Exception as e: r = 'erro (tento de novo em %d s): %s' % (TENTA_DE_NOVO, str(e)[:80]); _DEPOIS[nome] = agora + TENTA_DE_NOVO
        if r: feito[nome] = r
    return feito


def passo(agora=None, dono_ocupado=lambda: False, placa_ocupada=lambda: False, pendencias_do_dono=lambda: 0,
          resposta_sobra=lambda: (None, None, 0), fazer=None, pc=None, forca=False):
    """UMA volta do ciclo. Volta o que fez (para o registro e a prova)."""
    agora = agora or time.time(); feito = {'agiu': False}
    if not forca and agora - _ULTIMO[0] < PERIODO: return feito
    _ULTIMO[0] = agora; feito['agiu'] = True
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
