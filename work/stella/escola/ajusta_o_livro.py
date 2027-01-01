"""O PROFESSOR AJUSTA UMA CÓPIA DO LIVRO (dono 30/12 15:37 e 15:48): ela errou a prova com o livro aberto, e a causa quase sempre está no livro. Ele pega uma CÓPIA, e troca só as frases
que a fizeram errar. O livro de hoje não é tocado.

    o que ela errou, com o que escreveu e o certo → o professor lê o livro inteiro, e diz as trocas: o trecho como está, e como fica (pede)
    → ◇ cada troca vale? (o trecho está no livro, uma vez só · não traz uma pergunta da prova: isso é decorar) → a cópia (troca)

Quem a prova, com as mesmas perguntas, é prova_da_aula: acertou mais, e não perdeu nada do que já acertava, é ela que fica; senão, fica o de antes. O que ele errou ao ajustar volta a ele, na
cópia seguinte. Ele vê os erros de uma folha só: a outra é a que diz se a cópia ensinou. O LIVRO MESTRE fica de fora."""
import json, os, re, time
import casa, perguntas_novas

FORA = ('livro-mestre',)        # o que é proibido, nem a escola muda
VE = 20                         # quantos erros ele vê de uma vez
CASO, ESCREVEU = 1500, 900      # letras: a página de uma pergunta, e o que ela escreveu, como ele as lê

AJUSTA = ('Você é o PROFESSOR da Stella, uma menina que aprende lendo. Ela fez a prova de uma aula com o livro aberto, e errou. Você tem uma CÓPIA do livro: ajuste só o que a fez errar. A cópia vai fazer a '
          'mesma prova. Se ela acertar mais, sem perder nada do que já acertava, a sua cópia fica no lugar do livro.\n\n%s'
          'COMO ELA LÊ: ao pé da letra. Ela faz o que está escrito, na ordem em que está escrito. Quando erra, o mais comum é o livro dizer duas coisas que não combinam, deixar um caso de fora, ou ter um '
          'exemplo que puxa para o lado errado. Ache primeiro a CAUSA; só depois escreva.\n\n'
          'COMO AJUSTAR:\n'
          '· poucas trocas, e curtas. O que ela já acerta depende do resto do livro: não o reescreva.\n'
          '· cada coisa se diz uma vez só. O livro já fala desse caso? Conserte ali, e não escreva a mesma regra noutro lugar.\n'
          '· um exemplo ensina mais do que uma regra. O exemplo é INVENTADO por você, com outro assunto: nunca a pergunta da prova, nem ela com outras palavras.\n'
          '· nada de nome, de conversa nem de dado de gente de verdade.\n'
          '· a resposta "certa" de uma pergunta está errada, ou o livro não tem como ensiná-la? Não ajuste por ela: diga em "sem_conserto".\n\n'
          'A MATÉRIA: %s · A AULA: %s\nO LIVRO:\n<LIVRO>\n%s\n</LIVRO>\n\nO QUE SE PEDE A ELA, DEPOIS DO LIVRO:\n%s\n\n'
          'O QUE ELA ERROU (%d de %d perguntas%s):\n%s\n%s\n'
          'Responda SÓ com JSON: {"causa": "<por que ela errou, em uma ou duas frases>", "trocas": [{"de": "<um trecho do livro, copiado igual, letra por letra, que só aparece uma vez nele>", "para": "<como '
          'fica>"}], "sem_conserto": ["<a pergunta, e por quê>"]} — para acrescentar, o "de" é a frase depois da qual entra, e o "para" é ela e mais o que é novo.')


def pode(materia): return materia not in FORA


def faz(materia, aula, Q, linhas, tentou=()):
    """aula = o livro em que ela errou · Q, linhas = as perguntas, e cada uma corrigida · tentou = as cópias que ele já fez desta, e o que cada uma deu
    → {'aula': a cópia, 'causa', 'trocou': quantas, 'trocas': elas, 'sem_conserto': [as perguntas que não são culpa do livro]}; {'aula': None, 'causa', …}: ele leu, e não há o que trocar; ou
    None: ele não respondeu"""
    import escada
    if not pode(materia): return {'aula': None, 'causa': 'este livro não se ajusta: o que é proibido nem a escola muda'}
    vistas = as_que_ele_ve(Q, linhas)
    r = escada.pensa(pede(materia, aula, Q, linhas, vistas, tentou), (), uso='estudo difícil', aceita=lambda j: isinstance(j.get('trocas'), list), prazo=escada.SEM_PRAZO)['resposta']
    if not r: return None
    livro, n, fora = troca(aula['livro'], r['trocas'], Q); causa = ' '.join(str(r.get('causa') or '').split())[:300]; mais = [' '.join(str(x).split())[:200] for x in r.get('sem_conserto') or []]
    if not n: return {'aula': None, 'causa': '%s%s' % (causa or 'ele não achou o que trocar', ' (as trocas não serviram: %s)' % '; '.join(fora) if fora else ''), 'sem_conserto': mais}
    conta = '%s: o professor ajustou uma cópia, em %d trecho%s. A causa: %s' % (time.strftime('%d/%m/%Y'), n, 's' if n > 1 else '', causa or '-')
    return {'aula': dict(aula, livro=livro, _sobre=' · '.join(x for x in (str(aula.get('_sobre') or '').strip(), conta) if x)), 'causa': causa, 'trocou': n, 'trocas': r['trocas'], 'sem_conserto': mais}


# ── O QUE ELE LÊ ───────────────────────────────────────────────────────────────────────────────

def as_que_ele_ve(Q, linhas):
    """os erros de uma folha só, os primeiros VE: a outra folha não lhe é mostrada, e é ela que diz se a cópia ensinou, ou se ela decorou → [(a pergunta, ela corrigida)]"""
    E = [(q, l) for q, l in zip(Q, linhas) if not all(l['certo'].values())]; da_prova = [x for x in E if x[0].get('folha', 'prova') == 'prova']
    return (da_prova or E)[:VE]


def pede(materia, aula, Q, linhas, vistas, tentou=()):
    """a página do professor: o livro inteiro, o que ela errou e as cópias de antes"""
    import professor
    erros = '\n'.join('%d. A PERGUNTA:\n%s\n   ELA ESCREVEU: %s\n   O CERTO: %s' % (i, *_um_erro(q, l)) for i, (q, l) in enumerate(vistas, 1))
    n = sum(not all(l['certo'].values()) for l in linhas); escondidas = n - len(vistas)
    antes = ''.join(_uma_copia(t) for t in tentou)
    return AJUSTA % (professor.as_orientacoes(), materia, aula.get('aula') or materia, aula['livro'], aula.get('pedido') or '(só ler)',
                     n, len(Q), '; %d delas você não vê' % escondidas if escondidas else '', erros, antes)


def _um_erro(q, l):
    """a página da pergunta (sem a ficha inteira de quem responde, que é comprida e ele não ajusta) · tudo o que ela escreveu, que é como ela pensou · o certo"""
    pagina = re.sub(r'QUEM RESPONDE:\n.*?\n\n(?=CONVERSA:)', '', q['frase'], flags=re.S); R = {k: v for k, v in (l.get('resposta') or {}).items() if k not in ('falas', 'vezes') and not k.startswith('_')}
    return pagina[:CASO], json.dumps(R, ensure_ascii=False)[:ESCREVEU], json.dumps(q['gabarito'], ensure_ascii=False) + (' — ' + q['o_que_olhar'] if q.get('o_que_olhar') else '')


def _uma_copia(t):
    """o que ele já tentou, e no que deu"""
    if t['ficou']: return '\nVOCÊ JÁ AJUSTOU ESTE LIVRO UMA VEZ, E SERVIU: ela passou de %d para %d certas. O livro acima já está com essas trocas.\n' % (t['antes'], t['certas'])
    return '\nA CÓPIA QUE VOCÊ FEZ ANTES, E NÃO SERVIU: ela acertou %d, e sem a cópia eram %d%s. A causa que você viu: %s. As trocas, que não valem mais: %s\n' % (t['certas'], t['antes'],
        '; perdeu estas, que acertava: ' + ' · '.join('"%s"' % p for p in t['perdeu'][:6]) if t['perdeu'] else '', t['causa'] or '-', json.dumps(t['trocas'], ensure_ascii=False)[:2000])


# ── AS TROCAS, NA CÓPIA ─────────────────────────────────────────────────────────────────────────

def troca(livro, trocas, Q):
    """→ (o livro com as trocas que valem, quantas foram, [por que as outras não])"""
    from prova_da_aula import a_fala
    falas = {perguntas_novas.chave(f).strip(' .!?') for f in map(a_fala, Q) if len(f.split()) >= 4}; n, fora = 0, []
    for t in trocas:
        de, para = (str((t or {}).get(k) or '') for k in ('de', 'para')); qual = '"%s"' % de[:40]
        if not de.strip() or de == para: continue
        if livro.count(de) != 1: fora.append('%s %s' % (qual, 'não está no livro' if de not in livro else 'aparece mais de uma vez')); continue
        novo = perguntas_novas.chave(para); velho = perguntas_novas.chave(de)
        if any(f in novo and f not in velho for f in falas): fora.append(qual + ' trazia uma pergunta da prova'); continue
        livro = livro.replace(de, para); n += 1
    return livro, n, fora


def guarda(novo, aula):
    """a cópia que a fez acertar mais, num arquivo ao lado do que espera na folha → o endereço dela. O de antes fica"""
    arq = casa.pc_central('aulas', 'material', '%s-%s-copia-%s.json' % (novo['materia'], novo['nome'], time.strftime('%Y%m%d%H%M%S'))); os.makedirs(os.path.dirname(arq), exist_ok=True)
    with open(arq, 'w', encoding='utf-8', newline='\n') as f: f.write(json.dumps(aula, ensure_ascii=False, indent=1) + '\n')
    return arq
