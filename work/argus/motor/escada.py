# ARGUS NOVO · Fase A6 (aprovada 02/12 00:59): a ESCADA DE IA. O programa mede tudo (regra 18); a IA só OLHA o que o programa já
# achou suspeito (uma diferença do comparador, um toque que falhou) e diz, em palavras, o que parece ser — para o dono e para quem
# conserta. Ela NUNCA dá nem tira o selo: o selo continua sendo só do programa (setor_app/porta.py, motor/selo.py).
# A escada sobe só quando o degrau de baixo não resolve ("não sei", pouca certeza, sem chave, sem crédito, fora do ar):
#   PC (Ollama no PC do dono, qwen3-vl:8b, grátis) → Groq (grátis) → Haiku → Sonnet → Opus (pagos, conta da LOJA, crédito pré-pago).
# As chaves moram SÓ no PC do dono (variáveis GROQ_API_KEY e ANTHROPIC_API_KEY; regra 22) — nunca no projeto. Os nomes dos modelos e
# as datas em que as chaves vencem ficam em ~/.argus/escada.json (sem segredo nenhum), para trocar sem mexer no código.
import os, json, time, base64, datetime, urllib.request, urllib.error
CFG_ARQ = os.path.join(os.path.expanduser('~'), '.argus', 'escada.json')
PADRAO = {
    'degraus': [
        {'nome': 'PC', 'tipo': 'ollama', 'modelo': 'qwen3-vl:8b', 'url': 'http://localhost:11434'},
        {'nome': 'Groq', 'tipo': 'openai', 'modelo': 'meta-models/muse-spark-open', 'url': 'https://api.groq.com/openai/v1', 'chave': 'GROQ_API_KEY'},
        {'nome': 'Haiku', 'tipo': 'anthropic', 'modelo': 'claude-haiku-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [0.10, 0.50]},
        {'nome': 'Sonnet', 'tipo': 'anthropic', 'modelo': 'claude-sonnet-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [2.0, 10.0]},
        {'nome': 'Opus', 'tipo': 'anthropic', 'modelo': 'claude-opus-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [4.0, 20.0]},
    ],
    # preços por milhão de palavras-pedaço (entrada, saída), da tabela da Anthropic em 02/12/2026 (Haiku 5.5 até 100 mil pedaços)
    'certeza_minima': 0.7,
    'vence': {'ANTHROPIC_API_KEY': '2027-12-03'},   # a do Groq: o dono escreve a data que escolheu
    'credito_usd': 10.0, 'aviso_credito': 0.8,      # o crédito pré-pago do Claude (a escada soma o que gasta e avisa em 80%)
}
PERGUNTA = ('Você confere um app de loja. A 1ª imagem é a tela de HOJE e a 2ª o RETRATO APROVADO pelo dono. O programa mediu esta '
            'diferença: "%s". Responda SÓ com JSON: {"veredito": "defeito" | "igual" | "nao_sei", "certeza": 0 a 1, "motivo": '
            'uma frase em português simples, sem termos técnicos}. "igual" = a diferença não se vê ou não muda nada para quem usa.')


def cfg():
    c = json.loads(json.dumps(PADRAO))
    try: c.update(json.load(open(CFG_ARQ)))
    except Exception: pass
    return c


def _livro():
    f = os.path.join(os.path.dirname(CFG_ARQ), 'gasto.json')
    try: return f, json.load(open(f))
    except Exception: return f, {'usd': 0.0, 'por_degrau': {}}


def _anota_gasto(d, uso):
    if not d.get('usd_mtok') or not uso: return
    f, L = _livro(); usd = uso[0] / 1e6 * d['usd_mtok'][0] + uso[1] / 1e6 * d['usd_mtok'][1]
    L['usd'] = round(L['usd'] + usd, 6); L['por_degrau'][d['nome']] = round(L['por_degrau'].get(d['nome'], 0) + usd, 6)
    os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(L, open(f, 'w'))


def avisos(hoje=None):
    """Os avisos que a Sala e o relatório mostram: chave perto de vencer (≤ 15 dias), crédito do Claude acabando (≥ 80%) ou acabado."""
    c = cfg(); out = []; hoje = hoje or datetime.date.today()
    for k, d in c.get('vence', {}).items():
        dias = (datetime.date.fromisoformat(d) - hoje).days
        if dias < 0: out.append('a chave %s VENCEU em %s — crie outra (o Argus guia)' % (k, d))
        elif dias <= 15: out.append('a chave %s vence em %d dia(s) (%s) — renove antes (o Argus guia)' % (k, dias, d))
    _, L = _livro(); cr = c.get('credito_usd') or 0
    if L.get('sem_credito'): out.append('acabou o crédito do Claude — a escada segue só com o PC e o Groq; recarregue quando quiser')
    elif cr and L['usd'] >= cr * c.get('aviso_credito', 0.8): out.append('o crédito do Claude está acabando: gastos US$ %.2f de US$ %.2f' % (L['usd'], cr))
    return out


def _post(url, corpo, cab, tempo=90):
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), headers={'content-type': 'application/json', **cab})
    with urllib.request.urlopen(req, timeout=tempo) as r: return json.loads(r.read())


def _b64(png): return base64.b64encode(open(png, 'rb').read()).decode() if isinstance(png, str) else base64.b64encode(png).decode()


def _pergunta_degrau(d, texto, imagens):
    """Uma pergunta a UM degrau. Volta (resposta em JSON, (tokens de entrada, de saída)) ou levanta Pula(motivo)."""
    chave = os.environ.get(d['chave']) if d.get('chave') else None
    if d.get('chave') and not chave: raise Pula('sem a chave %s neste computador' % d['chave'])
    try:
        if d['tipo'] == 'ollama':
            r = _post(d['url'] + '/api/chat', {'model': d['modelo'], 'stream': False, 'format': 'json',
                      'messages': [{'role': 'user', 'content': texto, 'images': [_b64(i) for i in imagens]}]}, {}, tempo=180)
            return r['message']['content'], None
        if d['tipo'] == 'openai':
            cont = [{'type': 'text', 'text': texto}] + [{'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + _b64(i)}} for i in imagens]
            r = _post(d['url'] + '/chat/completions', {'model': d['modelo'], 'messages': [{'role': 'user', 'content': cont}],
                      'response_format': {'type': 'json_object'}}, {'authorization': 'Bearer ' + chave})
            return r['choices'][0]['message']['content'], None
        if d['tipo'] == 'anthropic':
            cont = [{'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png', 'data': _b64(i)}} for i in imagens] + [{'type': 'text', 'text': texto}]
            r = _post(d['url'] + '/v1/messages', {'model': d['modelo'], 'max_tokens': 400, 'messages': [{'role': 'user', 'content': cont}]},
                      {'x-api-key': chave, 'anthropic-version': '2023-06-01'})
            return ''.join(b.get('text', '') for b in r['content']), (r['usage']['input_tokens'], r['usage']['output_tokens'])
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors='ignore')[:300]
        if 'credit balance' in corpo.lower():
            f, L = _livro(); L['sem_credito'] = time.time(); os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(L, open(f, 'w'))
            raise Pula('sem crédito')
        raise Pula('o %s respondeu %d: %s' % (d['nome'], e.code, corpo[:120]))
    except (urllib.error.URLError, OSError, TimeoutError) as e: raise Pula('o %s não respondeu (%s)' % (d['nome'], getattr(e, 'reason', e)))
    raise Pula('tipo de degrau desconhecido: %s' % d['tipo'])


class Pula(Exception): pass


def olha(diferenca, foto_hoje, foto_retrato, ate=None):
    """A IA olha UM suspeito. Volta {'veredito', 'certeza', 'motivo', 'degrau', 'caminho'} — 'caminho' conta por onde a escada passou.
    ate = o degrau mais alto permitido (ex.: 'Groq' para não gastar). Sem crédito, os degraus pagos são pulados até recarregar."""
    c = cfg(); texto = PERGUNTA % diferenca; caminho = []
    _, L = _livro()
    for d in c['degraus']:
        if d.get('usd_mtok') and L.get('sem_credito') and time.time() - L['sem_credito'] < 6 * 3600:
            caminho.append('%s: pulado (sem crédito)' % d['nome'])
        else:
            try:
                txt, uso = _pergunta_degrau(d, texto, [foto_hoje, foto_retrato]); _anota_gasto(d, uso)
                if L.get('sem_credito') and d.get('usd_mtok'): L.pop('sem_credito', None); json.dump(L, open(_livro()[0], 'w'))   # recarregou: volta ao normal
                r = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
                v, ct = r.get('veredito'), float(r.get('certeza') or 0)
                if v in ('defeito', 'igual') and ct >= c['certeza_minima']:
                    return {'veredito': v, 'certeza': ct, 'motivo': r.get('motivo', ''), 'degrau': d['nome'], 'caminho': caminho + [d['nome'] + ': resolveu']}
                caminho.append('%s: %s (certeza %.2f) — sobe' % (d['nome'], v or 'resposta sem veredito', ct))
            except Pula as e: caminho.append('%s: pulado (%s)' % (d['nome'], e))
            except (ValueError, KeyError) as e: caminho.append('%s: resposta que não deu para ler — sobe' % d['nome'])
        if ate and d['nome'] == ate: break
    return {'veredito': 'nao_sei', 'certeza': 0, 'motivo': 'nenhum degrau resolveu — fica para o dono olhar', 'degrau': None, 'caminho': caminho}
