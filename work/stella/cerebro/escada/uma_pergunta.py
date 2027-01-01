"""UMA PERGUNTA SOBE A ESCADA: do motor mais barato que serve ao mais forte, até um resolver. Cada um só entra se houver quem pague, se ainda tiver cota e se não
estiver doente; quem não resolveu passa a vez ao de cima."""
import datetime, json, threading, time
import aviso, cotas
from . import quem_paga, saude_dos_motores as saude
from .motores import GRATIS, SO_PLANO, USO, Pula, cfg, custo
from .pergunta import pergunta


def pensa(texto, imagens=(), aceita=None, ate=GRATIS, de=None, prazo=None, ordem=None, uso=None):
    """→ {'resposta': o formulário de quem resolveu, ou None · 'degrau': quem · 'caminho': por onde passou · 'gasto' · 'ultima': sem ninguém ter certeza, a melhor que deu para ler}
    uso = o que este pensamento É (motores.USO): é ele que diz quem serve · aceita(resposta) = serve? Senão, sobe · prazo = os segundos de cada um
    para quem olha uma foto: ate = o mais alto que pode subir (None: todos) · de = por onde começa. ordem = só estes, nesta ordem (a própria escada)"""
    so_plano, conta, caminho, ultima = uso in SO_PLANO, {'usd': 0.0, 'pedacos': 0}, [], None
    for d in _quem_serve(USO[uso] if uso else ordem, de, ate):
        nome, paga = d['nome'], bool(d.get('usd_mtok')); b = quem_paga.bolso(so_plano) if paga else None; escreveu = ''
        fora, _ = _de_fora(d, b, so_plano)
        if fora: caminho.append('%s: pulado (%s)' % (nome, fora)); continue
        try:
            escreveu, uso_, b = _pergunta_ou_segue(d, texto, list(imagens), prazo, b, so_plano, caminho)
            if b == 'plano': caminho.append('%s: pelo plano da semana' % nome)
            if paga and uso_: usd = custo(d, uso_); cotas.gastou_claude(usd, b); conta['usd'] += usd; conta['pedacos'] += sum(uso_[:2])
            r = json.loads(escreveu[escreveu.find('{'):escreveu.rfind('}') + 1]); ultima = (r, nome); saude.acertou(nome)
            if aceita is None or aceita(r): return {'resposta': r, 'degrau': nome, 'caminho': caminho + [nome + ': resolveu'], 'gasto': conta}
            caminho.append('%s: não resolveu (%s) — sobe' % (nome, str(r)[:80]))
        except Pula as e: caminho.append('%s: pulado (%s)' % (nome, e)); saude.falhou(nome)
        except (ValueError, KeyError): caminho.append('%s: resposta que não deu para ler (%r) — sobe' % (nome, (escreveu or '')[:160])); saude.falhou(nome)
    return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': conta}


def _quem_serve(ordem, de, ate):
    D = cfg()['degraus']; nomes = [d['nome'] for d in D]
    if ordem: return [d for n in ordem for d in D if d['nome'] == n]
    D = D[nomes.index(de):] if de in nomes else D; nomes = [d['nome'] for d in D]
    return D[:nomes.index(ate) + 1] if ate in nomes else D


def _de_fora(d, b, so_plano=False):
    """por que este motor nem é perguntado, e quando ele volta (None: não se sabe). '' = está de pé. Não ter a chave neste computador não é doença dele"""
    if d.get('usd_mtok'):
        if not b: return 'o estudo só usa o plano da semana, e ele não está livre' if so_plano else 'sem o plano, e sem os créditos do mês, ou a chave deles neste computador', quem_paga.plano_volta() or None
    elif not quem_paga.a_chave(d['chave']): return 'sem a chave %s neste computador' % d['chave'], None
    elif not cotas.pode('groq'): return 'a cota de hoje acabou', cotas.acaba(cotas.periodo('groq'))
    if saude.doente(d['nome']): return 'falhou %d vezes seguidas; volta às %s' % (saude.SEGUIDAS, time.strftime('%H:%M', time.localtime(saude.volta(d['nome'])))), saude.volta(d['nome'])
    return '', None


def alguem_pode():
    """TODOS FORA? A pergunta que ninguém pôde pensar espera até isto mudar. Estão todos: o dono fica sabendo, e o plantão acorda quando o primeiro voltar (ninguem_de_pe)"""
    b = quem_paga.bolso(); fora = [(d['nome'], *_de_fora(d, b)) for d in cfg()['degraus']]
    if not all(porque for _, porque, _ in fora): return True
    ninguem_de_pe(fora); return False


_QUEDA = [0]                     # até quando vai a queda que já se contou


def ninguem_de_pe(fora):
    """NENHUM MOTOR ESTÁ DE PÉ, e uma pergunta espera: uma vez por queda o dono fica sabendo quem volta primeiro; e nessa hora o plantão acorda. fora = [(o motor, por que está fora, quando
    volta: None = não se sabe)]"""
    if time.time() < _QUEDA[0]: return
    volta, quem = min(((q, n) for n, _, q in fora if q), default=(None, '')); fim = _QUEDA[0] = volta or time.mktime((datetime.date.today() + datetime.timedelta(days=1)).timetuple())
    t = time.localtime(fim); hora = time.strftime('às %H:%M' if t[:3] == time.localtime()[:3] else 'no dia %d/%m, às %H:%M', t)
    cotas.avisa('motores-fora', 'Nenhum motor está de pé', 'A pergunta do senhor está guardada, e é respondida quando um voltar: %s' % ('o primeiro é o %s, %s' % (quem if quem == GRATIS else 'Claude', hora)
                if volta else 'não sei dizer quando'), grave=True, robo='argus', ate=fim, de_novo=True)
    acorda = threading.Timer(max(1, fim - time.time()), aviso.acorda); acorda.daemon = True; acorda.start()


def _pergunta_ou_segue(d, texto, imagens, prazo, b, so_plano, caminho):
    """→ (o que ele escreveu, o que gastou, o bolso que pagou). O plano não deu, pelo limite ou por uma falha: o MESMO motor segue pelos créditos; para estudar, não"""
    try: return (*pergunta(d, texto, imagens, prazo, b), b)
    except Pula as e:
        if b != 'plano' or so_plano: raise
        if not quem_paga.creditos(): raise Pula('%s; e sem os créditos do mês' % e)
        caminho.append('%s: o plano não deu (%s) — segue pelos créditos' % (d['nome'], e))
    return (*pergunta(d, texto, imagens, prazo, 'mes'), 'mes')
