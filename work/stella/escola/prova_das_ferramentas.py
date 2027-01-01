"""A PROVA DAS FERRAMENTAS: a lista mudou → com a aula de agora da leitura, ela responde às falas de cada ferramenta: sabe qual usar, e quando?

    as perguntas (supergerar.gerar_ferramentas: as que ela tem, as da Elia, e as que ainda não existem) → uma rodada (treino_aula.prova)
    → fica guardado no PC (ferramentas.PROVADAS) quanto ela acertou de cada uma, e o que errou. Ferramenta fraca = a linha dela não está clara: é a linha que se conserta

Quem pede é o ciclo (cerebro/ciclo: a lista de ferramentas mudou)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, time
import materias
from prova_da_aula import a_fala, acertou


def prova(log=print):
    """→ {'marca': a da lista, 'em', 'certas', 'de', 'notas': {de quem é: [certas, quantas]}, 'errou'}"""
    import supergerar, treino_aula; from fonte import ferramentas
    marca, (_, aula), Q = ferramentas.marca(), materias.a_de_agora('situacao'), supergerar.gerar_ferramentas(); notas, errou = {}, []
    for l in treino_aula.prova('situacao', log=log, dada={'aula': aula, 'arquivo': 'as-ferramentas.json', 'prova': Q, 'para': None, 'conta': {'nome': 'as ferramentas que ela tem', 'rodada': 1}})['linhas']:
        n = notas.setdefault(l['de'], [0, 0]); n[0] += acertou(l); n[1] += 1
        if not acertou(l): errou.append({'de': l['de'], 'caso': a_fala(l), 'certo': l['o_que_olhar'], 'disse': (l.get('resposta') or {}).get('o_que_fazer')})
    R = {'marca': marca, 'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'certas': len(Q) - len(errou), 'de': len(Q), 'notas': notas, 'errou': errou}
    with open(os.path.join(casa.pc_central(), ferramentas.PROVADAS), 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=1)
    return R
