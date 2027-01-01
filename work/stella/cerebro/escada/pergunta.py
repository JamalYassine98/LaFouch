"""PERGUNTAR A UM MOTOR: o Groq e o Claude, cada um pela porta dele, e o que cada recusa quer dizer. O Claude pelo plano da semana tem a conversa dele (claude_do_plano);
aqui é pela chave, que se paga."""
import json, re, time, urllib.error, urllib.request
import cotas
from . import claude_do_plano, foto, quem_paga
from .motores import Pula, segundos

MAX_SAIDA = 1500          # o teto do que o Claude escreve (paga-se só o que ele escreve): com 400 pedaços a resposta chegava cortada
ESPERA = 20               # s que a conversa aguenta esperar o minuto do Groq virar


def pergunta(d, texto, imagens=(), prazo=None, bolso=None, de_novo=False):
    """→ (o que o motor d escreveu, o que gastou em pedaços; None: de graça, ou já pago). Não respondeu: Pula, com o motivo"""
    if bolso == 'plano': return claude_do_plano.pergunta(d, texto, imagens, prazo), None
    chave = quem_paga.chave(d, bolso)
    if d['tipo'] not in PORTAS: raise Pula('tipo de degrau desconhecido: %s' % d['tipo'])
    try: return PORTAS[d['tipo']](d, chave, texto, imagens, segundos(prazo))
    except urllib.error.HTTPError as e: espera = _recusou(d, e, bolso, de_novo)
    except (urllib.error.URLError, OSError, TimeoutError) as e: raise Pula('o %s não respondeu (%s)' % (d['nome'], getattr(e, 'reason', e)))
    time.sleep(espera); return pergunta(d, texto, imagens, prazo, bolso, de_novo=True)


def _ao_groq(d, chave, texto, imagens, tempo):
    diz = [{'type': 'text', 'text': texto}] + [{'type': 'image_url', 'image_url': {'url': 'data:%s;base64,%s' % (foto.tipo(f), foto.em_letras(f))}} for f in imagens] if imagens else texto
    r, cabecalho = _manda(d['url'] + '/chat/completions', {'model': d['modelo'] if imagens else d.get('modelo_texto', d['modelo']), 'messages': [{'role': 'user', 'content': diz}], 'response_format': {'type': 'json_object'}},
                          {'authorization': 'Bearer ' + chave}, tempo)
    try: cotas.regua('groq', int(cabecalho['x-ratelimit-remaining-requests']), int(cabecalho['x-ratelimit-limit-requests']))      # quanto sobra, quem diz é ele
    except (KeyError, ValueError): pass
    return r['choices'][0]['message']['content'], None


def _ao_claude(d, chave, texto, imagens, tempo):
    diz = [{'type': 'image', 'source': {'type': 'base64', 'media_type': foto.tipo(f), 'data': foto.em_letras(f)}} for f in imagens] + [{'type': 'text', 'text': texto}]
    r, _ = _manda(d['url'] + '/v1/messages', {'model': d['modelo'], 'max_tokens': MAX_SAIDA, 'messages': [{'role': 'user', 'content': diz}]}, {'x-api-key': chave, 'anthropic-version': '2023-06-01'}, tempo)
    u = r['usage']; return ''.join(b.get('text', '') for b in r['content']), (u['input_tokens'], u['output_tokens'], u.get('cache_creation_input_tokens') or 0, u.get('cache_read_input_tokens') or 0)


PORTAS = {'openai': _ao_groq, 'anthropic': _ao_claude}


def _recusou(d, e, bolso, de_novo):
    """o que a recusa quer dizer → quantos segundos esperar para perguntar de novo; ou Pula. Acabou o crédito, ou a cota do dia: o degrau fecha (cotas)"""
    corpo = e.read().decode(errors='ignore')[:300]
    if 'credit balance' in corpo.lower(): cotas.sem_credito(bolso or 'mes'); raise Pula('sem crédito na conta d%s' % ('a reserva' if bolso == 'reserva' else 'o plano'))
    if e.code == 429 and d['tipo'] == 'openai':
        if _por_dia(corpo): cotas.fecha('groq'); raise Pula('a cota do %s acabou hoje' % d['nome'])
        espera = _quanto_espera(e.headers, corpo)
        if not de_novo and espera <= ESPERA: return espera
        raise Pula('o %s pediu %d s de pausa (limite por minuto)' % (d['nome'], espera))
    raise Pula('o %s respondeu %d: %s' % (d['nome'], e.code, corpo[:120]))


def _por_dia(corpo):
    """o limite que ele disse é o do dia, e não o do minuto?"""
    return any(x in corpo.lower() for x in ('per day', '(tpd)', '(rpd)'))


def _quanto_espera(cabecalho, corpo):
    try: return max(1, int(float((cabecalho or {}).get('retry-after'))))
    except (TypeError, ValueError): pass
    m = re.search(r'try again in (?:(\d+)m)?([\d.]+)s', corpo.lower())
    return max(1, int(int(m.group(1) or 0) * 60 + float(m.group(2)) + 0.999)) if m else 10


def _manda(url, corpo, cabecalho, tempo):
    """→ (a resposta, os cabeçalhos dela). O nome de quem pede vai sempre: o Groq barra o nome padrão do Python (05/12)"""
    q = urllib.request.Request(url, data=json.dumps(corpo).encode(), headers={'content-type': 'application/json', 'user-agent': 'LaFouch-Stella/1.0', **cabecalho})
    with urllib.request.urlopen(q, timeout=tempo) as r: volta = {k.lower(): v for k, v in r.headers.items()}; return json.loads(r.read()), volta
