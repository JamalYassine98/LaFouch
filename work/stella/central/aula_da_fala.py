"""A AULA QUE VEM NA FALA: quem sobe à cabeça, aprende.

    a fala da cabeça termina com o bloco AULA{…} (o formato: cabeca/instrucao.A_AULA) → ◇ propõe uma aula? o bloco sai da fala
    → a ficha ou a conversa: entra na memória na hora (aprende_na_hora)
    → o material e a receita: viram cartão, e esperam o senhor aprovar (aprova)

É o "propõe uma aula?" da página A SAÍDA e o cartão da página O COMO FEZ do circuito. O rascunho mora no PC: <caixa>/aulas/<id do pedido>.json."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re, time, zlib
import resposta_da_cabeca, saber_novo, folha, entra_na_memoria
from fonte.elia import a_trava; from fonte import ferramentas, programa

EM_ESPANHOL = {'respuestas': 'respostas', 'asunto': 'assunto', 'situacion': 'situacao', 'idioma': 'lingua', 'de_quien': 'de_quem', 'maneras': 'jeitos'}   # falando em espanhol, a cabeça às vezes escreve em espanhol também o nome do campo
_linha = lambda x: ' '.join(str(x or '').split())


def _arquivo(CX, pid): return os.path.join(CX, 'aulas', pid + '.json')


def _le(CX, pid):
    try: return json.load(open(_arquivo(CX, pid), encoding='utf-8'))
    except (OSError, ValueError): return None


def _escreve(CX, a): os.makedirs(os.path.join(CX, 'aulas'), exist_ok=True); json.dump(a, open(_arquivo(CX, a['id']), 'w', encoding='utf-8'), ensure_ascii=False)


# ── ◇ PROPÕE UMA AULA? ───────────────────────────────────────────────────────────────────────

def tira(fala, pid, CX, de=None):
    """◇ PROPÕE UMA AULA? → (a fala sem o bloco, o cartão como o app o desenha — ou None). O BLOCO NUNCA É FALA: sai dela sempre, vire cartão ou
    não. de = quem é só do dono (a Elia): a ficha é dela, e o versículo entra conferido."""
    m = re.search(r'AULA\s*(?=\{)', fala or '')
    if not m: return fala, None
    try: j, fim = json.JSONDecoder().raw_decode(fala, m.end())
    except ValueError: j, fim = {}, len(fala)   # cortado ou torto: vai do começo dele até o fim
    fala = (fala[:m.start()].rstrip() + '\n' + fala[fim:].lstrip()).strip(); j = {EM_ESPANHOL.get(casa.sem_acento(k).lower(), k): v for k, v in j.items()}
    return _o_material(fala, j, pid, CX) if j.get('material') else _a_ficha(fala, j, pid, CX, de)


def _a_ficha(fala, j, pid, CX, de):
    """a ficha de uma situação: os jeitos de ele dizer, o que responder, e como se resolve — uma conversa, um trabalho da cabeça (sessao), ou a
    RECEITA: de onde tirar (os passos), o que fazer com o que veio (a regra) e como entregar (a forma)"""
    lista = lambda L, n, t: [_linha(x)[:t] for x in (L if isinstance(L, list) else []) if isinstance(x, str) and x.strip()][:n]
    diz = lambda campo, *vale: j.get(campo) if j.get(campo) in vale else None
    porque, prova = [], {'de_onde': [], 'exemplo': None}; como = diz('resolve', 'receita', 'sessao', 'conversa') or ('receita' if j.get('resolve') == 'maos' else None)
    a = {'id': pid, 'estado': 'rascunho', 'titulo': _linha(j.get('titulo'))[:80], 'de_quem': _linha(j.get('de_quem')).lower(), 'para': diz('para', 'dono', 'cliente', 'todos') or 'dono', 'lingua': diz('lingua', 'es') or 'pt',
         'situacao': re.sub(r'[^a-z0-9-]+', '-', casa.sem_acento(str(j.get('situacao') or '')).lower()).strip('-')[:60], 'assunto': _linha(j.get('assunto'))[:160],
         'jeitos': lista(j.get('jeitos'), 12, 80), 'respostas': lista(j.get('respostas'), 8, None), 'resolve': como,
         'faz': _linha(j.get('faz')) or None, 'nao': _linha(j.get('nao')) or None,
         'passos': _passos(j.get('passos'), pid, porque, prova) if como == 'receita' else None, 'regra': _linha(j.get('regra')) or None, 'forma': _linha(j.get('forma')) or None}
    if como == 'receita' and not a['passos']:   # sem de onde tirar (ou com um programa que muda coisas), não há o que seguir sozinho: fica com a cabeça
        a['resolve'] = 'sessao'; a['porque'] = '; '.join(porque)[:200] or None; print('a receita não entrou: %s' % (a['porque'] or 'passos fora do combinado'), flush=True)
    if de: a.update(de_quem=de, para='dono', resolve='conversa', passos=None, respostas=[r for r in map(a_trava.trava, a['respostas']) if r])
    falta = [k for k in ('titulo', 'situacao', 'assunto', 'jeitos', 'respostas') if not a[k]] + ([] if a['de_quem'] in casa.oficios() else ['de_quem'])
    if falta:   # incompleto: não há cartão. O que ele pediu e não veio é dito, nunca calado; o que a Elia guardaria sozinha fica só no registro
        print('a aula não virou cartão: falta %s' % ', '.join(falta), flush=True); return (fala if de else (fala + '\n\n(O rascunho da aula veio incompleto e não virou cartão. Me peça de novo.)').strip()), None
    _escreve(CX, a)
    return (fala or 'Preparei o rascunho, senhor. Leia e me diga o que mudar.'), {'id': pid, 'estado': 'rascunho', 'titulo': a['titulo'], 'situacao': a['assunto'], 'quem': _de_quem_e_como(a), 'jeitos': a['jeitos'], 'respostas': a['respostas'],
        **({'ferramenta': _a_ferramenta(a, prova)} if a['passos'] else {})}


def _a_ferramenta(a, prova):
    """O CARTÃO MOSTRA A FERRAMENTA, e não a aula dela: o que faz · de onde tira (medido, quando o programa rodou aqui) · um exemplo do que voltou de verdade · o que nunca faz · quem a fez"""
    so_le = ferramentas.so_le(a['passos'])
    return {'nome': a['titulo'], 'faz': a['faz'] or a['assunto'], 'de_onde': list(dict.fromkeys(prova['de_onde'])) or ['não abriu site nem arquivo: o que diz sai do próprio programa'], 'exemplo': prova['exemplo'],
            'nunca': [x for x in (a['nao'], so_le and 'não grava, não apaga e não muda nada: só lê') if x], 'entrega': a['forma'], 'quem_fez': QUEM_FEZ}


QUEM_FEZ = 'quem fez e testou foi a cabeça'


def quem_fez(cartao):
    """a frase com que ela conta ao dono de quem é a ferramenta que chegou; '' = não é uma ferramenta"""
    f = (cartao or {}).get('ferramenta'); return 'A ferramenta "%s" foi pedida por mim: %s, e não eu. Falta o senhor aprovar.' % (f['nome'], QUEM_FEZ) if f else ''


def _de_quem_e_como(a):
    """a linha do cartão: de quem é a ficha, para quem, e como se resolve"""
    nome = 'todos os robôs' if a['de_quem'] == casa.TODOS else a['de_quem'].capitalize()
    como = {'conversa': ' · responde pela conversa, sem subir', 'sessao': ' · é trabalho: sobe à cabeça' + (' (%s)' % a['porque'] if a.get('porque') else ''), None: ''}.get(a['resolve'])
    if a['resolve'] == 'receita': como = ' · faz sozinho seguindo a receita: ' + ' → '.join(map(_em_palavras, a['passos'])) + (' · a regra: ' + a['regra'] if a['regra'] else '') + (' · entrega: ' + a['forma'] if a['forma'] else '')
    return '%s, para %s%s' % (nome, {'dono': 'o dono', 'cliente': 'o cliente', 'todos': 'todos'}[a['para']], como)


def _passos(P, pid, porque, prova):
    """A RECEITA, passo a passo, conferida: os gestos que o corpo sabe (com o alvo: o nome, ou "<frase>" = o que ele disser na hora), as
    ferramentas da lista que rodam na hora, e qualquer programa que só lê — um do projeto, ou um que a cabeça fez agora (o texto dele vai com a
    ficha). O programa é provado aqui, debaixo da trava (fonte/programa): o que muda alguma coisa não entra. → a lista, ou None (porque = os motivos) · prova = recebe de onde
    cada passo tirou, e o que voltou"""
    import gestos
    L = []
    for g in P if isinstance(P, list) else []:
        if not isinstance(g, dict): return None
        if g.get('ferramenta'):
            n = str(g['ferramenta']).strip().lower()
            if n not in ferramentas.FERRAMENTAS or ferramentas.da_sessao(n) or n == 'maos': return None
            L.append({'ferramenta': n}); prova['de_onde'].append('a ferramenta "%s" da casa' % n)
        elif g.get('programa'):
            n = str(g['programa']).strip(); x = {'programa': n[:160], 'args': [str(a)[:120] for a in (g.get('args') if isinstance(g.get('args'), list) else [])][:6]}
            if not programa.existe(n):
                feito = resposta_da_cabeca.no_lugar(pid, n)
                if not feito or not feito.endswith('.py'): porque.append('não achei o programa "%s"' % n[:60]); return None
                x['codigo'] = open(feito, encoding='utf-8').read(); x['programa'] = os.path.basename(feito)[:80]
                if len(x['codigo']) > programa.CODIGO: porque.append('o programa "%s" é grande demais para a ficha' % x['programa']); return None
            ok, disse = programa.roda(x, str(g.get('exemplo') or ''), prova['de_onde'])
            if not ok: porque.append('o programa "%s" não roda sozinho: %s' % (x['programa'], disse)); return None
            L.append(x); prova['exemplo'] = {'disse': _linha(g.get('exemplo')) or None, 'veio': disse[:600]}
        elif g.get('faz') in gestos.GESTOS:
            alvo = gestos.GESTOS[g['faz']]; prova['de_onde'].append('a tela do app, no celular'); L.append({'faz': g['faz'], **({alvo: _linha(g.get(alvo) or '<frase>')[:60]} if alvo else {})})
        else: return None
    return L or None


def _em_palavras(g):
    """um passo da receita, como o cartão o diz"""
    if g.get('ferramenta'): return 'consultar ' + g['ferramenta']
    if g.get('programa'): return 'rodar "%s" (%s, só lê)' % (os.path.basename(g['programa']) + ''.join(' ' + a for a in g.get('args') or []), 'o programa que ela fez agora' if g.get('codigo') else 'já existe no projeto')
    alvo = g.get('tela') or g.get('texto'); dele = alvo == '<frase>'
    return {'vai': 'ir à tela que o senhor disser' if dele else 'ir a "%s"' % alvo, 'toca': 'tocar no que o senhor disser' if dele else 'tocar em "%s"' % alvo,
            'foto': 'tirar a foto', 'olha': 'olhar a tela', 'vem': 'ir à sua tela', 'sai': 'sair da sua tela', 've_dono': 'ver a sua tela'}.get(g['faz'], g['faz'])


def _o_material(fala, j, pid, CX):
    """O MATERIAL ESCOLAR que a cabeça preparou: o arquivo da aula, na pasta da sessão dela. É conferido aqui (a matéria existe, o formulário é o
    dela, cada pergunta tem a resposta certa) e guardado no PC; aprovado, vai à FOLHA. O que não serve é dito na fala, nunca calado."""
    import materias, prova_da_aula
    try:
        arq = resposta_da_cabeca.no_lugar(pid, j['material'])
        if not arq or not arq.endswith('.json'): raise ValueError('não achei o arquivo da aula')
        a = json.load(open(arq, encoding='utf-8')); materia = str(j.get('materia') or '').strip(); nome_bom = re.fullmatch('[a-z-]+', materia); ja_tem = materias.aulas(materia) if nome_bom else []
        if not ja_tem and not (nome_bom and str(a.get('_materia') or '').strip()): raise ValueError('a matéria "%s" não existe na escola, e a aula não diz o nome dela ("_materia")' % materia)
        ultima = json.load(open(ja_tem[-1], encoding='utf-8')) if ja_tem else {'formulario': a.get('formulario') or 'falta'}   # a matéria nova nasce com a primeira aula (depois_da_prova.guarda_a_aula), e o formulário é o dela
        if a.get('formulario') != ultima['formulario'] or not str(a.get('livro') or '').strip() or not str(a.get('pedido') or '').strip(): raise ValueError('a aula precisa do livro, do pedido e do mesmo formulário da matéria')
        perguntas = [q for k in ('prova', 'paralela') for q in a.get(k) or []]; velhas = {q['frase'] for k in ('prova', 'paralela') for q in ultima.get(k) or []}
        if not a.get('prova') or not a.get('paralela') or not all(isinstance(q, dict) and q.get('frase') and q.get('gabarito') for q in perguntas): raise ValueError('faltam as duas provas, com a resposta certa em cada pergunta')
        novas = [prova_da_aula.a_fala(q) for q in perguntas if q['frase'] not in velhas]
        if not novas: raise ValueError('nenhuma pergunta é nova')
    except (OSError, ValueError, KeyError) as e: return fala + '\n\n(O material ainda não pode ir para a folha: %s.)' % e, None
    nome = re.sub(r'^\d+-', '', os.path.basename(arq)[:-5]); guardado = os.path.join(CX, 'aulas', 'material', pid + '.json'); os.makedirs(os.path.dirname(guardado), exist_ok=True)
    open(guardado, 'w', encoding='utf-8', newline='\n').write(json.dumps(a, ensure_ascii=False, indent=1) + '\n')
    titulo = _linha(j.get('titulo') or nome.replace('-', ' '))[:80]; ensina = [_linha(x) for x in (j.get('ensina') or []) if str(x).strip()]
    _escreve(CX, {'id': pid, 'estado': 'rascunho', 'titulo': titulo, 'ensina': ensina, 'material': {'materia': materia, 'nome': nome, 'arquivo': guardado}})
    return (fala or 'Preparei o material, senhor. Leia e me diga o que mudar.'), {'id': pid, 'estado': 'rascunho', 'titulo': titulo, 'material': True, 'quem': 'a Stella',
        'situacao': 'Material escolar. Aprovado, vai para a folha; ela estuda quando o senhor mandar.', 'jeitos': novas, 'respostas': ensina}


# ── ENTRA NA MEMÓRIA: na hora, ou com o sim do dono ─────────────────────────────────────────────────────────

def espera_o_dono(CX, cartao):
    """só o material e a receita esperam o sim dele no cartão. As outras saem da fila: ninguém espera por elas"""
    if cartao.get('material'): return True
    a = _le(CX, cartao['id'])
    if a and a.get('resolve') == 'receita' and a.get('passos'): return True
    if a: _escreve(CX, dict(a, estado='explicada'))
    return False


def aprende_na_hora(CX, pid, quem, log=print):
    """ELA APRENDE NA HORA: o que subiu e a cabeça ensinou entra na memória, sem cartão; da próxima vez quem responde é ela"""
    try: r = aprova(CX, pid, '%s aprendeu ao subir à cabeça' % quem); log('%s aprendeu ao subir à cabeça: %s fichas, %s respostas' % (quem, r.get('fichas'), r.get('licoes')))
    except Exception as e: log('%s não guardou o que aprendeu (segue): %s' % (quem, str(e)[:200]))


def aprova(CX, pid, de_onde='aula da Stella, aprovada pelo dono'):
    """◇ O SENHOR APROVA? A aula entra na memória pela entrada única (entra_na_memoria.colhido), no lugar que a bibliotecária dá; o material espera na
    FOLHA, e a escola prova. → o resumo"""
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{3,60}', str(pid or '')): raise ValueError('aula: id inválido')
    a = _le(CX, pid)
    if a is None: raise ValueError('não achei o rascunho desta aula no PC')
    if a.get('estado') == 'aprovada': return {'aula': 'aprovada', 'ja': True}
    if a.get('material'): folha.poe_aula(pid, a['titulo'], a['material']); entrou = {'folha': True}
    else: r = entra_na_memoria.colhido([saber_novo.frase(_colhido(a, pid, de_onde))]); entrou = {'fichas': r.get('fichas'), 'licoes': r.get('licoes')}
    _escreve(CX, dict(a, estado='aprovada', aprovada_em=time.strftime('%Y-%m-%d %H:%M:%S')))
    return dict(aula='aprovada', **entrou)


def _colhido(a, pid, de_onde):
    """a aula, na forma em que a memória recebe o que se colhe"""
    como = {'por': a['resolve'], 'de': 'dono'} if a.get('resolve') in ('sessao', 'conversa') else \
           {'ferramenta': 'maos', 'passos': a['passos'], **{k: a[k] for k in ('regra', 'forma', 'faz', 'nao') if a.get(k)}, 'de': 'dono', 'em': time.strftime('%Y-%m-%d')} if a.get('resolve') in ('receita', 'maos') and a.get('passos') else None   # (quem segue a receita: ferramentas._maos)
    return {'id': 'aula-%d' % (zlib.crc32(('%s|%s|%s' % (a['de_quem'], a['lingua'], a['situacao'])).encode()) % 10 ** 9), 'area': a['de_quem'], 'pergunta': a['assunto'], 'assunto': a['assunto'],
            'situacao': a['situacao'], 'lingua': a['lingua'], 'para': a['para'], 'em_palavras': a['assunto'][:120], 'colhido': {'jeitos': a['jeitos'], 'respostas': a['respostas']},
            'de': 'colheita', 'de_onde': '%s em %s (pedido %s)' % (de_onde, time.strftime('%d/%m/%Y %H:%M'), pid), 'julgado': False, 'ao_dono': None, 'em': time.strftime('%Y-%m-%dT%H:%M:%S'), **({'resolve': como} if como else {})}
