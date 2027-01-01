"""O MATERIAL DE ESTUDO: as aulas que esperam por ela, inteiras, para o senhor ler antes de aprovar.

    o rascunho que ela escreveu, e espera a palavra dele (<caixa>/aulas: aula_da_fala) · as aulas e as conversas que esperam na folha (folha.esperam)
    → de cada uma, só o que ela ENSINA a mais do que a escola já tem, e as perguntas novas da prova (conta)
    e O QUE ESPERA O SENHOR, da folha: o que só ele resolve, com o que entraria e por que espera (conta_o_que_espera); a resposta dele é folha.o_dono_disse

O texto de cada aula vai à parte: o app só o busca quando ela é aberta."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, glob, json, os, re
import biblioteca, ciclo, materias, pagina, folha


def _acrescenta(velho, novo):
    """o que o livro novo diz a mais que o de hoje → [{c: o capítulo, x} | {t: a regra, x: o que ela diz}]. Nada é cortado calado"""
    ja = {l.strip() for l in (velho or '').split('\n')}; R = []; frase = lambda v: v[:1].upper() + v[1:].lower()
    for l in (x.strip() for x in novo.split('\n')):
        if not l or l in ja: continue
        capitulo = re.match(r'=+\s*(?:CAP[ÍI]TULO[^—:-]*[—:-]\s*)?(.*?)\s*=+$', l) or re.match(r'([^a-zà-ÿ]{4,60})$', l); regra = re.match(r'\d+\.\s*([^a-zà-ý.,]{4,})[.,]\s*(.*)', l)
        if capitulo: R.append({'c': frase(capitulo.group(1))[:80], 'x': ''})
        elif regra: R.append({'t': frase(regra.group(1))[:80], 'x': regra.group(2)[:1].upper() + regra.group(2)[1:]})
        elif R: R[-1]['x'] = (R[-1]['x'] + '\n' + re.sub(r'^- ', '', l)).strip()       # a linha solta é da regra, ou do capítulo, de cima
        else: R.append({'x': l})
    for r in R: r['x'] = r['x'] if len(r['x']) <= 3000 else r['x'][:2960] + ' … (o resto está no arquivo da aula)'
    return R[:60]


def _para_ler(arquivo, materia, titulo, nome):
    """→ ({regras, prova: as perguntas que a aula de hoje não tem}, quantas perguntas a prova tem)"""
    novo, velho = json.load(open(arquivo, encoding='utf-8')), materias.a_de_agora(materia, nome)[1]; Q = materias.perguntas(novo)
    R = _acrescenta(velho.get('livro'), novo['livro']); ja = {q['frase'] for q in materias.perguntas(velho)}
    if R and R[0].get('c', '').lower() == titulo.lower(): R[0] = {'x': R[0]['x']}      # (o título já está em cima)
    return {'regras': [r for r in R if len(r) > 1 or r['x']], 'prova': [pagina.fala(q['frase'])[1][:200] for q in Q if q['frase'] not in ja][:80]}, len(Q)


def espera(CX):
    """→ ({aulas: [{id, t, m: a matéria, c: o caderno, estado: 'ler' | 'folha', de: 'stella' | 'professor', n: as perguntas}], frases: {cliente, dono: quantas conversas esperam, c},
    estantes}, o texto de cada aula: {id: [a página]})"""
    M, P, dela = [], {}, set()
    def poe(id_, titulo, materia, nome, arquivo, estado, de, diz=''):
        try: p, n = _para_ler(arquivo, materia, titulo, nome)
        except (OSError, ValueError, KeyError): return
        if not p['regras']: return                                    # não ensina nada que a escola já não tenha: não há o que ler
        c = materias.cartao(materia, arquivo); M.append({'id': id_, 't': titulo[:80], 'm': c['nome'], 'c': c['caderno'], 'estado': estado, 'de': de, 'n': n}); P['aula-' + id_] = [dict(p, diz=diz)]
    for f in sorted(glob.glob(os.path.join(CX, 'aulas', '*.json')), key=os.path.getmtime, reverse=True):
        try: a = json.load(open(f, encoding='utf-8')); m = a['material']
        except (OSError, ValueError, KeyError): continue
        if not m: continue
        dela.add(m['arquivo'])
        if a.get('estado') != 'aprovada' and not any(x['estado'] == 'ler' for x in M): poe(a['id'], a['titulo'], m['materia'], m['nome'], m['arquivo'], 'ler', 'stella', pagina.texto(' '.join(a.get('ensina') or [])))   # o rascunho mais novo é o que vale
    try: F = folha.esperam(ciclo._copia())
    except Exception: F = []
    for x in F:
        n = x.get('novo') or {}
        if n.get('tipo') == 'aula': poe(x['id'], n.get('titulo') or x['pergunta'], n['materia'], n['nome'], n['arquivo'], 'folha', 'stella' if n['arquivo'] in dela else 'professor')
    de = [x.get('para') for x in F if (x.get('novo') or {}).get('tipo') == 'frase']; cliente = de.count('cliente')
    return {'aulas': M, 'frases': {'cliente': cliente, 'dono': len(de) - cliente, 'c': biblioteca.CONVERSA}, 'estantes': biblioteca.estantes(M)}, P


def conta(CX, canal):
    """os textos que mudaram, e depois a lista: o app nunca pede um que ainda não chegou"""
    lista, P = espera(CX); biblioteca.manda_as_paginas(CX, canal, P); canal('escola/material', lista)


NA_TELA, LETRAS = 60, 300       # quantas das que o esperam vão de uma vez, e quanto cabe em cada texto


def conta_o_que_espera(CX, canal):
    """O QUE ESPERA O SENHOR → {total, tipos: {conversa · escolha · regra · aula · pergunta: quantas}, lista: as mais novas, prontas para ele ler (folha.do_dono)}"""
    try: E = folha.do_dono(ciclo._copia())
    except (OSError, ValueError): E = []
    curta = lambda t: ' '.join(str(t or '').split())[:LETRAS]
    canal('escola/espera', {'total': len(E), 'tipos': dict(collections.Counter(x['tipo'] for x in E)), 'lista': [dict(x, o_que=curta(x['o_que']), porque=curta(x['porque']), traz=list(map(curta, x['traz']))) for x in E[:NA_TELA]]})
