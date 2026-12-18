import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MEDIDA (dono 16/12 23:08: "vamos por sua recomendação"; estudo: work/esbocos/intelecto-maior-no-cerebro/ESTUDO-APRENDER-SEM-ESQUECER.md, PARTE 2):
# o LoRA da língua real serve à CONVERSA? A trava do dono é "só liga se ajudar e não prejudicar" — duas perguntas que ninguém tinha medido:
#   0 · o INSTRUMENTO: o LoRA liga mesmo SÓ NO PEDIDO? as mesmas falas sujas no modelo puro · com o LoRA pedido · com o LoRA ligado no
#       servidor inteiro (o jeito das provas da escola; volta a desligar em seguida). Pedido = servidor inteiro ≠ puro → liga. (`confere` = só isto)
#   A · a frase que JÁ ESTÁ LIMPA sai igual? (todas as provas da escola foram com frase suja)
#   B · limpar a frase antes melhora o ENTENDER (a aula da situação)? três leituras das mesmas perguntas: a fala como veio da colheita ·
#       a fala suja · a fala suja limpa antes pelo LoRA.
# Tudo com o que a escola já tem: os livros e formulários das aulas, o gerador das provas (supergerar; as frases da parte 'prova', que o
# treino do LoRA nunca viu), o sujador da língua real e o maior que está de pé (o LoRA ligado só no pedido de limpar). SÓ MEDE: não muda
# nada, não vai ao cérebro. Roda como pedido "estuda" (matéria intelecto).
import re, json, random
sys.path[:0] = [casa.cerebro(), casa.escola()]
from intelecto import maior
import supergerar

COLHEITA = casa.escola('intelecto', 'colheita'); LINGUA = {'pt': 'português', 'es': 'espanhol'}
so_letras = lambda s: ' '.join(re.findall(r'\w+', str(s or '').lower()))   # a mesma frase: só pontuação, maiúscula e espaço podem mudar (o acento conta)


def capitulos(livro, lg):   # o livro por capítulos (o mesmo corte de treina.livro_da_lingua): a linha [pt] ou [es] só entra na língua dela
    fora = '[es]' if lg == 'pt' else '[pt]'
    return '\n'.join(re.sub(r'^\[(pt|es)\] ?', '', l) for l in livro.split('\n') if not l.startswith(fora))


def main(n=100, semente=16122308, so=''):
    livro_l, forma_l = maior.aula('lingua-real'); livro_s, forma_s = maior.aula('situacao'); R = random.Random(semente); diz = lambda *a: print(*a, flush=True)
    with maior.ligado(diz) as anota:
        diz('os LoRAs que valem: %s · os que este maior carrega: %s' % (sorted(maior.loras()), maior.carregados()))
        def limpa(fala, lg, lora):
            f, seg, _n, _t = anota(capitulos(livro_l, lg), 'Língua: %s\nFala: %s' % (LINGUA[lg], fala), forma_l, 300, lora=lora)
            return str(f.get('frase_limpa') or ''), seg, f.get('sem_lora')
        def situacao(corpo, gabarito):   # a leitura da conversa (maior.gaveta): a mais próxima, se bate; senão nenhuma (0)
            f, seg, _n, _t = anota(livro_s, corpo, forma_s, 300)
            return (str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0') == gabarito['numero'], seg

        # ── 0 · o LoRA liga mesmo só no pedido? ──
        P = supergerar.gerar_real(n, COLHEITA, semente=semente, parte='prova'); i = maior.carregados().get('lingua-real'); Z = {'falas': 0, 'pedido_diferente_do_puro': 0, 'pedido_igual_ao_servidor_inteiro': 0}
        for q in P[:20] if i is not None else []:
            fala = re.search(r'Fala: (.*)', q['frase']).group(1); puro = limpa(fala, q['lingua'], None)[0]; pedido = limpa(fala, q['lingua'], 'lingua-real')[0]
            try: maior._pede(maior.PORTA, '/lora-adapters', [{'id': i, 'scale': 1.0}]); inteiro = limpa(fala, q['lingua'], None)[0]
            finally: maior._pede(maior.PORTA, '/lora-adapters', [{'id': i, 'scale': 0.0}])
            Z['falas'] += 1; Z['pedido_diferente_do_puro'] += pedido != puro; Z['pedido_igual_ao_servidor_inteiro'] += pedido == inteiro
            diz('  0 · %s | puro: %s | pedido: %s | servidor inteiro: %s' % (fala, puro, pedido, inteiro))
        diz('RESULTADO 0 ' + json.dumps(Z, ensure_ascii=False))
        if so == 'confere': return

        # ── A · a frase limpa sai igual? ──
        T = {'puro': 0, 'lora': 0}; S = []
        for q in P:
            fala = q['gabarito']['frase_limpa']
            for k, lora in (('puro', None), ('lora', 'lingua-real')):
                r, seg, sem = limpa(fala, q['lingua'], lora); ig = so_letras(r) == so_letras(fala); T[k] += ig
                if lora: S.append(seg)
                if sem: diz('  ATENÇÃO: este maior não carrega o LoRA de %s — a leitura "lora" saiu no modelo puro' % sem)
                if not ig: diz('  A MUDOU (%s) · %s → %s' % (k, fala, r))
        A = {'frases_limpas': len(P), 'saiu_igual_modelo_puro': T['puro'], 'saiu_igual_com_lora': T['lora'], 'limpar_mediana_s': sorted(S)[len(S) // 2] if S else None}
        diz('RESULTADO A ' + json.dumps(A, ensure_ascii=False))

        # ── B · limpar antes melhora o entender? ──
        Q = []
        for q in supergerar.gerar_situacao(4 * n, COLHEITA, semente=semente, livro=livro_s):
            fala = re.search(r'cliente: (.*)', q['frase']).group(1); suja, truques = supergerar._real_ruido(fala, q['lingua'], R)
            if truques and so_letras(suja) != so_letras(fala): Q.append((q, fala, suja, truques))
            if len(Q) == n: break
        C = {'como_veio': 0, 'suja': 0, 'suja_limpa_pelo_lora': 0}
        for q, fala, suja, truques in Q:
            limpou, _seg, _sem = limpa(suja, q['lingua'], 'lingua-real'); troca = lambda f: q['frase'].replace('cliente: ' + fala, 'cliente: ' + f, 1)
            v = {'como_veio': situacao(q['frase'], q['gabarito'])[0], 'suja': situacao(troca(suja), q['gabarito'])[0], 'suja_limpa_pelo_lora': situacao(troca(limpou), q['gabarito'])[0]}
            for k in C: C[k] += v[k]
            diz('  B %s · veio: %s | suja: %s | limpa: %s | %s' % (''.join('C' if v[k] else 'E' for k in C), fala, suja, limpou, '+'.join(truques)))
        B = dict(C, perguntas=len(Q))
        diz('RESULTADO B ' + json.dumps(B, ensure_ascii=False))
    diz('TABELA ' + json.dumps({'A': A, 'B': B}, ensure_ascii=False))


def instrumento(n=12):
    """O "SEM TREINO" É MESMO O MODELO PURO? (17/12 19:05: a nota SEM treino da mesma lista deu 761 com um LoRA da situação carregado e 741
    com outro; o pedido sem o campo `lora` devia ser o modelo puro.) Num servidor à parte, com os LoRAs que valem + o da situação da escola,
    as mesmas n perguntas respondidas de cinco jeitos: sem o campo · todos pedidos em 0 · só o da situação · só os outros · todos em 1.
    Diz quantas respostas de "sem o campo" são idênticas a cada um dos outros. SÓ MEDE."""
    diz = lambda *a: print(*a, flush=True); livro, forma = maior.aula('situacao'); gg = casa.pc_escola('lora', 'situacao', 'treino', 'situacao.gguf', materia='intelecto')
    Q = [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', 'rotulos-treino.jsonl', materia='intelecto'), encoding='utf-8')][:n]; porta = maior.PORTA + 1
    with maior.ligado(diz, porta=porta, escola={'situacao': gg}):
        diz('GET /lora-adapters: ' + json.dumps(maior._pede(porta, '/lora-adapters', prazo=5), ensure_ascii=False)); C = maior.carregados(porta); s = C['situacao']
        def pede(q, lora, cache=True):
            M = [{'role': 'system', 'content': livro}, {'role': 'user', 'content': q['frase']}]
            r = maior._pede(porta, '/completion', dict({'prompt': maior._pede(porta, '/apply-template', {'messages': M})['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': cache}, **({} if lora is None else {'lora': lora})))
            return r.get('content') or ''
        J = (('sem o campo', None), ('todos em 0', [{'id': i, 'scale': 0.0} for i in C.values()]), ('só o da situação', [{'id': s, 'scale': 1.0}]),
             ('só os outros', [{'id': i, 'scale': 1.0} for i in C.values() if i != s]), ('todos em 1', [{'id': i, 'scale': 1.0} for i in C.values()]), ('sem o campo, de novo no fim', None))
        R = {nome: [pede(q, lora) for q in Q] for nome, lora in J}
        an = maior.usa(porta); P = [(an(livro, q['frase'], forma, 300)[0], an(livro, q['frase'], forma, 300, lora='situacao')[0]) for q in Q]; fo = lambda t: json.loads(t[t.find('{'):t.rfind('}') + 1] or '{}')
        diz('PELA PORTA (maior.usa) · sem treino idêntico a "todos em 0": %d de %d · com o da situação idêntico a "só o da situação": %d de %d' % (sum(p[0] == fo(t) for p, t in zip(P, R['todos em 0'])), len(Q), sum(p[1] == fo(t) for p, t in zip(P, R['só o da situação'])), len(Q)))
        # A MEMÓRIA DO SERVIDOR (cache_prompt: ele guarda o começo já lido — o livro — para não reler): o guardado com um treino ligado suja a leitura seguinte, com outro?
        z = [{'id': i, 'scale': 0.0} for i in C.values()]; so = [{'id': i, 'scale': 1.0 if i == s else 0.0} for i in C.values()]
        S1 = [pede(q, z, False) for q in Q]; S2 = [pede(q, z, False) for q in Q]; T1 = [pede(q, so, False) for q in Q]
        V = [(pede(q, so), pede(q, z)) for q in Q]   # alternando com a memória ligada, como a prova e a conversa fazem
        diz('SEM A MEMÓRIA DO SERVIDOR · puro × puro de novo: %d de %d · alternando COM a memória: o puro igual ao puro limpo %d de %d · o da situação igual ao limpo %d de %d' % (
            sum(a == b for a, b in zip(S1, S2)), len(Q), sum(v[1] == a for v, a in zip(V, S1)), len(Q), sum(v[0] == a for v, a in zip(V, T1)), len(Q)))
        ve = lambda t: (fo(t).get('bate'), fo(t).get('mais_proxima'))
        diz('  só a DECISÃO (bate + qual livro) · alternando com a memória: o puro igual ao limpo %d de %d · o da situação %d de %d' % (sum(ve(v[1]) == ve(a) for v, a in zip(V, S1)), len(Q), sum(ve(v[0]) == ve(a) for v, a in zip(V, T1)), len(Q)))
        for nome, _ in J[1:]: diz('"sem o campo" idêntico a "%s": %d de %d' % (nome, sum(a == b for a, b in zip(R['sem o campo'], R[nome])), len(Q)))
        diz('"todos em 0" idêntico a "sem o campo, de novo no fim": %d de %d' % (sum(a == b for a, b in zip(R['todos em 0'], R['sem o campo, de novo no fim'])), len(Q)))
        diz('GET /lora-adapters no fim: ' + json.dumps(maior._pede(porta, '/lora-adapters', prazo=5), ensure_ascii=False))


if __name__ == '__main__':
    if sys.argv[1:2] == ['instrumento']: instrumento()
    else: main(so=(sys.argv[1:] or [''])[0])
