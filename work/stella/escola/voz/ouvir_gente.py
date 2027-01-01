"""OUVE GENTE NOVA: pessoas que ela nunca ouviu, das duas línguas misturadas, sem ninguém dizer qual é. O Ouvido de verdade (cerebro/ouvido/sons) diz a língua e as palavras.

    junta gente nova → escuta uma pessoa → compara as palavras → certo ou errado, na tela, na hora → ◇ falta gente? → a nota vai ao boletim
    → cada uma vira uma lição: o que ela ouviu, ao lado do que a pessoa disse, no material “ouvido” do Intelecto (escola/treina)"""
import casa
import csv, json, os, random, re, sys, time
from voz import prova_de_ouvido
from voz.prova_de_ouvido import LINGUAS

GENTE = 30        # pessoas por língua, em cada prova
DE_FORA = re.compile(r'"|\b(?:the|and|of|is|are|you|your|my|with|this|that|what|who|how|why|where|love|don.?t|can.?t|i.?m|it.?s)\b', re.I)        # nome de música e de filme: entre aspas, ou com palavras que só o inglês tem


def aula():
    sys.path[:0] = [casa.cerebro('voz')]; import lugares, sons        # (lugares: os cômodos da voz no caminho)
    ja = prova_de_ouvido.le('ouvir.json', {'ja': []}); fila = gente_nova(set(ja['ja'])); pares = []
    with prova_de_ouvido.prova('ouvir', 1, 'Entender gente', 'Escutei uma pessoa que eu nunca tinha ouvido. Que língua é, e o que ela disse?', len(fila)) as na_tela:
        for lg, arq, escrito in fila:
            frase = 'Uma pessoa falou %d palavras' % len(escrito.split()); na_tela.pergunta(frase); t0 = time.time()
            try: soou, disse = sons.escuta(_som(lg, arq))
            except Exception as e: print('   (não ouvi %s: %s)' % (arq, str(e)[:80]), flush=True); continue
            nota, certo = acertou(lg, escrito, soou, disse); ja['ja'].append(arq); pares.append({'lingua': lg, 'escrito': escrito, 'ouvido': disse, 'nota': round(nota, 2), 'de': 'gente'})
            na_tela.resposta(frase, {'lingua': LINGUAS[lg], 'palavras': escrito}, {'lingua': LINGUAS[soou], 'palavras': disse}, certo, time.time() - t0)
            print('%s %.2f [%s→%s] %s → %s' % ('CERTO ' if all(certo.values()) else 'ERRADO', nota, lg, soou, escrito[:70], disse[:70]), flush=True)
    vira_licao(pares); prova_de_ouvido.guarda('ouvir.json', ja)


def _som(lg, arq): return casa.pc_escola('entonacao', lg, 'clips', arq)


def gente_nova(vistos):
    """vistos = os sons que ela já ouviu → [(a língua, o som, a frase)], até GENTE de cada língua, misturadas. Só frase curta, da língua dela, que duas pessoas conferiram; uma por pessoa, sorteada"""
    csv.field_size_limit(10 ** 8); sorteio = random.Random(len(vistos)); fila = []
    for lg in LINGUAS:
        P = {}        # a pessoa → as frases dela
        for r in csv.reader(open(casa.pc_escola('entonacao', lg + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if len(r) > 3 and 3 <= len(r[2].split()) <= 9 and str(r[3]).isdigit() and int(r[3]) >= 2 and r[1] not in vistos and da_lingua(r[2], lg): P.setdefault(r[0], []).append((lg, r[1], r[2]))
        G = sorted(P); sorteio.shuffle(G); fila += [x for x in [sorteio.choice(P[g]) for g in G[:GENTE * 3]] if os.path.exists(_som(lg, x[1]))][:GENTE]
    sorteio.shuffle(fila); return fila


def da_lingua(frase, lg):
    """a frase serve: tem a marca da língua dela (sem marca nenhuma, nem gente saberia dizer qual é), e nada de fora"""
    from intelecto import lingua; return lingua(frase) == lg and not DE_FORA.search(frase)


def acertou(lg, escrito, soou, disse):
    """→ (a nota das palavras, {lingua: certo?, palavras: certo?}); só conta como certa com as duas"""
    import dito; nota = dito.texto_ok(escrito, disse); return nota, {'lingua': soou == lg, 'palavras': nota >= dito.NOTA_TEXTO}


def vira_licao(pares):
    with open(casa.pc_escola('ouvido.jsonl', materia='intelecto'), 'a', encoding='utf-8') as o: o.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in pares)
