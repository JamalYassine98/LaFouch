"""✎ O BOLETIM: a última nota de cada matéria, e as das aulas dela. Não é um caderno novo: é a leitura das provas que ela fez (provas_feitas) e das matérias que
a escola tem hoje (materias). ◇ A nota veio ruim? O livro volta à folha, e o professor ajusta uma cópia dele (volta_a_folha).

    python3 boletim.py → mostra o boletim de agora"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, time
import ajusta_o_livro, folha, materias, prova_da_aula, provas_feitas


def da_aula(f):
    """de uma aula da escola, o que se mostra dela: o título, o que ela pergunta e as opções"""
    return provas_feitas.uma_vez('aula', f, lambda f: {k: v for k, v in json.load(open(f, encoding='utf-8')).items() if k in ('aula', 'pedido', 'formulario')}, os.path.getmtime)


def de_hoje():
    """→ [{n: a matéria, v: a nota da última prova, d: o dia, aulas: [{n, v, d}]}], na ordem do cartão de cada uma. Sem prova ainda: só o nome"""
    ultima, B, dia = {}, [], lambda e: time.strftime('%d/%m', time.localtime(e))
    for m, aula, nota, f in provas_feitas.da_mais_nova(): ultima.setdefault((m, materias.nome_da_aula(aula)), (nota, provas_feitas.hora(f)))
    for d in materias.todas():
        m = os.path.basename(d); c, T = materias.cartao(m), {}
        if c['sem_prova']: continue
        for f in sorted(glob.glob(os.path.join(d, '*.json'))):
            try: T[materias.nome_da_aula(f)] = str(da_aula(f).get('aula') or '')
            except (OSError, ValueError): T[materias.nome_da_aula(f)] = ''
        titulo = lambda k: (lambda v: v[:1].upper() + v[1:])(T[k] if T[k] and list(T.values()).count(T[k]) == 1 else k.replace('-', ' '))[:60]   # dois títulos iguais: o nome do arquivo diz qual é
        A = [{'n': t, 'v': int(v + .5), 'd': dia(e)} for (v, e), t in sorted(((ultima[m, k], titulo(k)) for k in T if (m, k) in ultima), key=lambda x: -x[0][1])]
        B.append((c['lugar'], c['nome'], {'v': A[0]['v'], 'd': A[0]['d'], 'aulas': A[:20]} if A else {}))
    return [dict({'n': n}, **x) for _, n, x in sorted(B, key=lambda b: b[:2])]


def volta_a_folha():
    """◇ O BOLETIM VEIO RUIM? (dono 30/12 15:37) O livro da última nota de cada aula, se é a de hoje e está abaixo do que se pede (prova_da_aula.DOMINA), volta à folha, para o professor ajustar uma CÓPIA
    dele; uma vez por prova. Quem chama: o fim de um estudo (conta_o_estudo.fim) → os títulos dos que voltaram"""
    ultima, V = {}, []
    for m, arq, nota, f in provas_feitas.da_mais_nova(provas_feitas.ENSAIO): ultima.setdefault((m, materias.nome_da_aula(arq)), (nota, f))
    for (m, nome), (nota, f) in ultima.items():
        arquivo, aula = materias.a_de_agora(m, nome); onde = os.path.join(materias.pasta(m), arquivo + '.json')
        if nota >= 100 * prova_da_aula.DOMINA or not aula or materias.nome_da_aula(arquivo) != nome or materias.cartao(m)['sem_prova'] or not ajusta_o_livro.pode(m) or not provas_feitas.e_deste_livro(f, aula, onde): continue
        L = json.load(open(f, encoding='utf-8'))['linhas']
        if folha.poe_ajuste(m, nome, aula.get('aula') or nome.replace('-', ' '), onde, os.path.basename(f), prova_da_aula.o_que_errou(L, L)): V.append('%s: %s (%d)' % (m, aula.get('aula') or nome, nota))
    return V


def fotografa():
    """A FOTO DO BOLETIM, para ela mostrar no chat: as notas que a Central já mostra → a marca do arquivo e as de hoje em palavras, para ela falar do que está lá; '' = nenhuma prova feita"""
    from PIL import Image, ImageDraw, ImageFont
    from resposta_da_cabeca import FOTOS
    B = [x for x in de_hoje() if x.get('v') is not None]; hoje = time.strftime('%d/%m')
    if not B: return ''
    n = (len(B) + 1) // 2; I = Image.new('RGB', (1500, 130 + 58 * n), '#ebdec0'); d = ImageDraw.Draw(I); letra = ImageFont.load_default()   # (a letra que vem com ele não tem "ç")
    for f in ('georgia.ttf', 'arial.ttf', 'DejaVuSans.ttf'):
        try: letra = ImageFont.truetype(f, 30); break
        except OSError: pass
    escreve = lambda x, y, t, cor, **k: d.text((x, y), t, fill=cor, font=letra, **k); escreve(40, 34, 'Meu boletim', '#4d4a44'); escreve(1460, 34, 'a nota da última prova', '#8a7f66', anchor='ra')
    for i, x in enumerate(B):
        a, y = 40 + i // n * 740, 110 + i % n * 58; d.line([(a, y + 46), (a + 680, y + 46)], fill='#d6c8a6', width=2)
        escreve(a, y, x['n'][:26], '#4d4a44'); escreve(a + 600, y, x['d'], '#8a7f66', anchor='ra'); escreve(a + 680, y, str(x['v']), '#2f7d4f' if x['v'] >= 90 else '#a3392f' if x['v'] < 75 else '#4d4a44', anchor='ra')
    nome = 'boletim-%d.jpg' % int(time.time() * 1000); os.makedirs(FOTOS, exist_ok=True); I.save(os.path.join(FOTOS, nome), quality=90); H = [x for x in B if x['d'] == hoje]
    return 'ARQUIVO{fotos/%s} tirei a foto do meu boletim e ela já está no chat, com a nota da última prova de %d matérias%s' % (nome, len(B), '. As de hoje: ' + ', '.join('%s %d' % (x['n'], x['v']) for x in H) if H else '; hoje não fiz prova')


if __name__ == '__main__': print(de_hoje())
