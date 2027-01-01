"""UMA PERGUNTA SOBE A ESCADA: do motor mais barato que serve ao mais forte, até um resolver. Cada um só entra se houver quem pague, se ainda tiver cota e se não
estiver doente; quem não resolveu passa a vez ao de cima."""
import json, time
import cotas
from . import saude_dos_motores as saude
from .motores import GRATIS, SO_PLANO, USO, Pula, SemChave, cfg, custo
from .pergunta import pergunta
from .quem_paga import bolso


def pensa(texto, imagens=(), aceita=None, ate=GRATIS, de=None, prazo=None, ordem=None, emergencia=False, uso=None):
    """→ {'resposta': o formulário de quem resolveu, ou None · 'degrau': quem · 'caminho': por onde passou · 'gasto' · 'ultima': sem ninguém ter certeza, a melhor que deu para ler}
    uso = o que este pensamento É (motores.USO): é ele que diz quem serve · aceita(resposta) = serve? Senão, sobe · prazo = os segundos de cada um · emergencia = pode tocar na reserva
    para quem olha uma foto: ate = o mais alto que pode subir (None: todos) · de = por onde começa. ordem = só estes, nesta ordem (a própria escada)"""
    so_plano, conta, caminho, ultima = uso in SO_PLANO, {'usd': 0.0, 'pedacos': 0}, [], None
    for d in _quem_serve(USO[uso] if uso else ordem, de, ate):
        nome, paga = d['nome'], bool(d.get('usd_mtok')); b = bolso(emergencia, so_plano) if paga else None; escreveu = ''
        fora = _de_fora(d, paga and not b, so_plano, emergencia)
        if fora: caminho.append('%s: pulado (%s)' % (nome, fora)); continue
        try:
            escreveu, uso_, b = _pergunta_ou_segue(d, texto, list(imagens), prazo, b, emergencia, so_plano, caminho)
            if b == 'plano': caminho.append('%s: pelo plano da semana' % nome)
            if paga and uso_: usd = custo(d, uso_); cotas.gastou_claude(usd, b); conta['usd'] += usd; conta['pedacos'] += sum(uso_[:2])
            r = json.loads(escreveu[escreveu.find('{'):escreveu.rfind('}') + 1]); ultima = (r, nome); saude.acertou(nome)
            if aceita is None or aceita(r): return {'resposta': r, 'degrau': nome, 'caminho': caminho + [nome + ': resolveu'], 'gasto': conta}
            caminho.append('%s: não resolveu (%s) — sobe' % (nome, str(r)[:80]))
        except Pula as e:
            caminho.append('%s: pulado (%s)' % (nome, e))
            if not isinstance(e, SemChave): saude.falhou(nome)
        except (ValueError, KeyError): caminho.append('%s: resposta que não deu para ler (%r) — sobe' % (nome, (escreveu or '')[:160])); saude.falhou(nome)
    return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': conta}


def _quem_serve(ordem, de, ate):
    D = cfg()['degraus']; nomes = [d['nome'] for d in D]
    if ordem: return [d for n in ordem for d in D if d['nome'] == n]
    D = D[nomes.index(de):] if de in nomes else D; nomes = [d['nome'] for d in D]
    return D[:nomes.index(ate) + 1] if ate in nomes else D


def _de_fora(d, sem_bolso, so_plano, emergencia):
    """por que este motor nem é perguntado. '' = pode"""
    if sem_bolso: return 'o estudo só usa o plano da semana, e ele não está livre' if so_plano else 'sem o plano, sem os créditos do mês%s, ou sem o caderno das cotas' % (' e sem reserva' if emergencia else '')
    if d['tipo'] == 'openai' and not cotas.pode('groq'): return 'a cota de hoje acabou'
    if saude.doente(d['nome']): return 'falhou %d vezes seguidas; volta às %s' % (saude.SEGUIDAS, time.strftime('%H:%M', time.localtime(saude.volta(d['nome']))))
    return ''


def _pergunta_ou_segue(d, texto, imagens, prazo, b, emergencia, so_plano, caminho):
    """→ (o que ele escreveu, o que gastou, o bolso que pagou). O plano não deu, pelo limite ou por uma falha: o MESMO motor segue pelos créditos; para estudar, não"""
    try: return (*pergunta(d, texto, imagens, prazo, b), b)
    except Pula as e:
        if b != 'plano' or so_plano: raise
        b = cotas.bolso(0, emergencia)
        if not b: raise Pula('%s; e sem os créditos do mês' % e)
        caminho.append('%s: o plano não deu (%s) — segue pelos créditos' % (d['nome'], e))
    return (*pergunta(d, texto, imagens, prazo, b), b)
