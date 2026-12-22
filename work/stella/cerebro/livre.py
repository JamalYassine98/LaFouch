import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O TEMPO LIVRE DA STELLA (dono 22/12 00:00–00:14: "eu quero dar AINDA MAIS liberdade para ela no tempo livre" · "Ela é livre… ISSO JÁ EXISTE" ·
# "Concordo em fazer agora"; o desenho: o circuito, a caixa A VONTADE). ALGO ACONTECE (cerebro/ciclo.MOTIVOS: acabou um estudo, virou o dia — sem
# relógio) → ela OLHA o que aconteceu e ESCOLHE (intelecto.quer: a vontade) → FAZ DE VERDADE → ESCREVE no caderno (intelecto.caderno) → escolhe de
# novo, até querer descansar. A CERCA: só o que está em PODE, e tudo o que está lá só LÊ; o que ela escreve é o caderno, e ele não entra na memória
# nem na escola (aula nova segue o caminho de sempre: rascunho → o dono aprova → a folha → a escola prova). Só o Intelecto, no PC: não gasta plano
# nem créditos. O DONO FALOU, ou um estudo começou: ela para entre um passo e o outro.
# O caderno: <caixa>/caderno.jsonl, uma linha por coisa feita: {em, motivo, escolha, quero, porque, sobre, lapis, tinta | desenho, s: os segundos que levou}. Quem o conta ao dono:
# fonte/ferramentas._andamento. A Bíblia entra aqui quando o texto existir no projeto.
import glob, json, os, re, time
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]


def _arq(CX): return os.path.join(CX, 'caderno.jsonl')


def paginas(CX=None):
    """o caderno, da página mais velha para a mais nova"""
    try: return [json.loads(l) for l in open(_arq(CX or casa.pc_central()), encoding='utf-8') if l.strip()]
    except (OSError, ValueError): return []


def _simples(campo, v):
    """um campo da prova em PALAVRAS SIMPLES (22/12 00:21: lendo "tipo: subir" ela escreveu que subir é "tirar uma foto nova"): a ferramenta pelo que
    ela faz (a lista de sempre: fonte/ferramentas.FERRAMENTAS) e o tipo pelo que o livro dela diz que é"""
    if campo == 'ferramenta':
        if not v: return 'não usar nenhuma ferramenta'
        from fonte.ferramentas import FERRAMENTAS
        serve = re.split(r' — |; | \(|: ', FERRAMENTAS[v][0])[0].strip() if v in FERRAMENTAS else ''
        return 'usar a ferramenta "%s"%s' % (v, ', que serve para: ' + serve if serve else ', que não existe')
    if campo == 'tipo': return {'subir': 'dizer que não tem como fazer ou responder sozinha e passar o pedido ao motor, que pensa e faz', 'pergunta': 'fazer uma pergunta à pessoa',
                                'resposta': 'dar uma resposta, sem perguntar nada'}.get(v, str(v))
    return '%s: %s' % (campo.replace('_', ' '), v if v not in ('', None) else 'nada')


def _erros(P):
    """o que ela errou na última prova e ainda não reviu → (o nome para não repetir, o material), ou None"""
    F = [f for f in glob.glob(casa.pc_escola('candidatos', '*', 'aula-*.json', materia='intelecto'))]
    for f in sorted(F, key=os.path.getmtime, reverse=True)[:4]:
        try: r = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError): continue
        if '(antes)' in str(r.get('arquivo')): continue   # a rodada com o livro velho não é a nota dela
        ja = {p.get('sobre') for p in P}
        for q in r.get('linhas') or []:
            fala = q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].strip(); nome = 'erro: ' + fala[-120:]
            if all(q['certo'].values()) or nome in ja: continue
            R, g = q.get('resposta') or {}, q.get('gabarito') or {}; E = [k for k, v in q['certo'].items() if not v]
            return nome, 'A PERGUNTA DA PROVA:\n%s\n\nO QUE VOCÊ ENTENDEU: %s\nO QUE VOCÊ RESPONDEU: %s\n\nO CERTO: %s%s' % (
                fala, R.get('interpretacao') or '-', ' · '.join([_simples(k, R.get(k)) for k in E] + ([R['fala']] if R.get('fala') else [])), ' · '.join(_simples(k, g.get(k)) for k in E), ' — ' + q['o_que_olhar'] if q.get('o_que_olhar') else '')
        return None
    return None


def _conversa(P):
    """a última conversa com o dono, se ela ainda não a releu → (o nome, as falas), ou None"""
    import conversa
    L = [x for x in conversa._todas(casa.STELLA) if x.get('texto')][-10:]
    if not L: return None
    nome = 'conversa: ' + str(L[-1].get('em'))
    return None if any(p.get('sobre') == nome for p in P) else (nome, '\n'.join('%s: %s' % ('dono' if x.get('de') == 'dono' else 'você', ' '.join(x['texto'].split())[:500]) for x in L))


def _duvida(P):
    """uma pergunta para o dono, uma por vez: com a última conversa e o que ela acabou de escrever → (o nome, o material), ou None (já há uma esperando)"""
    if any(p.get('escolha') == 'perguntar' and not p.get('resposta') for p in P[-12:]): return None
    c = _conversa([]) or ('', ''); e = '\n'.join('- ' + p['tinta'] for p in P[-3:] if p.get('tinta'))
    return ('pergunta: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), 'A ÚLTIMA CONVERSA:\n%s%s' % (c[1], '\n\nO QUE VOCÊ ESCREVEU NO CADERNO:\n' + e if e else '')) if c[1] or e else None


def _desenho(P):
    """sempre pode, quantos quiser (dono 22/12 01:29: "por que no máximo um? O nome é literalmente tempo livre") → (o nome, o que já desenhou, para não repetir)"""
    return 'desenho: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), '\n'.join('- ' + p['desenho']['nome'] for p in P if p.get('desenho'))[-600:]


PODE = {'rever': ('olhar de novo uma pergunta que errei na prova e entender o que confundi', _erros),
        'reler': ('reler a última conversa com o senhor', _conversa),
        'perguntar': ('escrever uma pergunta para o senhor', _duvida),
        'desenhar': ('desenhar no caderno alguma coisa que eu quiser, a lápis, e colorir', _desenho),
        'descansar': ('descansar, até acontecer algo', None)}


def aconteceu(CX):
    """O MOTIVO: o que mudou no mundo dela → a marca (o último estudo que acabou · o dia), ou None (não é o PC dela)"""
    if not os.path.isdir(CX): return None
    import estuda
    e = estuda.folha(CX); return [e.get('em') if e.get('estado') == 'parado' and e.get('resumo') else None, time.strftime('%Y-%m-%d')]


def _diz(CX, m, antes):
    """o que aconteceu, em palavras"""
    import estuda; T = []
    if m[0] and (not antes or m[0] != antes[0]):
        try: c = json.loads(estuda.folha(CX)['resumo']).get('conta')
        except (KeyError, ValueError): c = None
        if c: T.append('Acabou um estudo: %s.' % c[:700])
    if not antes or m[1] != antes[1]: T.append('Começou um dia novo.')
    return '\n'.join(T)


def vive(CX=None, log=print, I=None):
    """o tempo livre, do que aconteceu até ela querer descansar → o que fez, em uma linha, ou None (nada novo). I = a prova troca o Intelecto"""
    CX = CX or casa.pc_central(); m = aconteceu(CX); P = paginas(CX)
    if not m: return None
    antes = P[-1].get('motivo') if P else None
    if antes == m: return None                       # o PC só religou: nada mudou no mundo dela
    if I is None: import intelecto as I; from intelecto import maior
    else: maior = I
    if not maior.vivo(prazo=2): raise RuntimeError('o tempo livre espera o Intelecto ligar')
    import dono, estuda
    diz = _diz(CX, m, antes)
    if not diz: return None
    t0 = dono.ultima(CX)[0]; livre = lambda: dono.ultima(CX)[0] == t0 and estuda.folha(CX).get('estado') != 'estudando' and not estuda._RODANDO   # só olha: quem fecha um estudo é o plantão (estuda.rodando)
    ficha = casa.personalidade(casa.STELLA, falar=True); feito = []   # sem limite de vezes: ela para quando quer descansar (as 30 últimas coisas feitas cabem na leitura dela)
    def tela():   # a Central vê a página na hora
        try: sys.path.insert(0, casa.escola()); import aula_ao_vivo; aula_ao_vivo.conta_tela(CX, log)
        except Exception as x: log('o caderno na tela (segue): %s' % str(x)[:120])
    while True:
        if not livre(): fim = 'parou: o senhor falou, ou um estudo começou'; break
        dá = {k: f(P) if f else None for k, (_, f) in PODE.items()}; pode = {k: PODE[k][0] for k in PODE if dá[k] or k == 'descansar'}
        q = I.quer(ficha, diz, '\n'.join('- %s: %s' % (p['escolha'], p.get('tinta') or (p.get('desenho') or {}).get('nome') or '') for p in feito[-30:]), pode); e = q.get('escolha')
        if e not in pode: raise RuntimeError('a escolha dela não veio: %s' % str(q)[:120])
        p = {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': m, 'escolha': e, 'quero': q.get('quero'), 'porque': q.get('porque')}
        if dá[e]:
            if not livre(): fim = 'parou: o senhor falou, ou um estudo começou'; break
            t = time.time()
            if e == 'desenhar':
                c = I.desenha(ficha, p['quero'], p['porque'], dá[e][1])
                if not c.get('partes'): raise RuntimeError('o desenho dela não veio')
                p.update(sobre=dá[e][0], desenho={k: c[k] for k in ('nome', 'partes')})
            else: c = I.caderno(ficha, PODE[e][0], dá[e][1]); p.update(sobre=dá[e][0], lapis=c.get('lapis'), tinta=c.get('tinta'))
            p['s'] = round(time.time() - t, 1)
        with open(_arq(CX), 'a', encoding='utf-8') as a: a.write(json.dumps(p, ensure_ascii=False) + '\n')
        P.append(p); feito.append(p); tela(); log('o tempo livre: ela quis %s — "%s" (%s)%s' % (e, p['quero'], p['porque'], ' · escreveu: "%s"' % p['tinta'] if p.get('tinta') else ' · desenhou: %s' % p['desenho']['nome'] if p.get('desenho') else ''))
        if e == 'descansar': fim = 'descansou'; break
    return 'o tempo livre: %s · %s' % (', '.join(p['escolha'] for p in feito) or 'nada', fim)


def conta(CX=None):
    """o que ela fez no último tempo livre, para quem o dono pergunta (ferramentas._andamento) → [uma frase por coisa]"""
    P = paginas(CX); P = [p for p in P if p.get('motivo') == P[-1].get('motivo')] if P else []
    return ['no tempo livre, às %s, a Stella quis %s porque "%s"%s' % (p['em'][11:16], {'rever': 'rever um erro da prova', 'reler': 'reler a conversa com o dono', 'perguntar': 'deixar uma pergunta para o dono', 'desenhar': 'desenhar'}.get(p['escolha'], p['escolha']), p.get('porque'), ' e escreveu no caderno: "%s"' % p['tinta'] if p.get('tinta') else ' e desenhou no caderno: %s' % p['desenho']['nome'] if p.get('desenho') else '') for p in P]
