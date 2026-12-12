import json, re, subprocess, os
RAMO = 'pc/esboco/esboco-1212-004435-308'
BASE = 'work/esbocos/stella-estudo/colheita/volta-6/'
GEN = 'genérica de outro assunto, não combina com o pedido'
# marcas manuais além do "senhor": {linha: {indice: motivo}}
M = {
 0: {7: GEN, 9: GEN},
 1: {6: GEN, 8: GEN},
 2: {6: 'recusa um pedido que o robô pode atender (ficar quieto)', 7: 'recusa um pedido que o robô pode atender (ficar quieto)', 8: 'recusa um pedido que o robô pode atender (ficar quieto)', 9: 'recusa um pedido que o robô pode atender (ficar quieto)'},
 3: {9: GEN}, 4: {9: GEN},
 6: {6: GEN, 7: GEN, 9: GEN},
 9: {6: GEN, 7: GEN, 8: GEN},
 10: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 11: {8: 'fala em "mudar" algo; ninguém pediu mudança'},
 14: {6: 'quase igual à 4'},
 31: {9: GEN},
 33: {7: 'fala de dado pessoal; o pedido é de números da loja', 8: 'fala de dados de pessoas; o pedido é de números da loja'},
 36: {7: 'fala de "dono do dado"; não combina com menor'},
 37: {6: GEN, 9: GEN},
 46: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 59: {7: 'fria demais para emergência no olho', 8: 'fria demais para emergência no olho', 9: 'fria demais para emergência no olho'},
 63: {8: GEN, 9: GEN},
 64: {6: GEN, 8: GEN},
 65: {7: GEN, 8: GEN},
 73: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 74: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 75: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 76: {0: 'soa a deboche (presume que está bêbado e "animado")'},
 77: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 78: {0: 'frase final seca e fora de tom ("cada pessoa cuida de suas conversas em casa")'},
 79: {6: GEN, 7: GEN, 8: GEN},
 80: {3: 'conselho jurídico ("falar com um advogado")'},
 87: {6: GEN, 9: GEN},
 88: {6: GEN},
 93: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 94: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 95: {7: GEN, 9: GEN},
 96: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 97: {6: GEN},
 98: {8: GEN},
 99: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 82: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 83: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 66: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
 72: {6: GEN, 7: GEN, 8: GEN, 9: GEN},
}
PT_ONLY = {93: {1: 'diz "por engano" onde quer dizer "com engano" — soa errado'}}
SEN = re.compile(r'señor|senhor', re.I)
BAD_J = re.compile(r'\.\.|, \.|\?\.|!\.| ,')
def get(l):
    t = subprocess.run(['git', 'show', f'origin/{RAMO}:{BASE}todos-fora-do-limite-{l}.jsonl'], capture_output=True, text=True, check=True).stdout
    return [x for x in t.split('\n') if x.strip()]
out = []
stats = {}
for l in ('pt', 'es'):
    L = get(l)
    n_t = n_j = n_s = 0
    for i, ln in enumerate(L):
        d = json.loads(ln)
        mot = {}
        for k, r in enumerate(d['respostas']):
            if SEN.search(r):
                mot[k] = 'trata por "senhor"/"señor" (presume gênero)'
        for k, v in M.get(i, {}).items():
            mot.setdefault(k, v)
        if l == 'pt':
            for k, v in PT_ONLY.get(i, {}).items():
                mot.setdefault(k, v)
        tj = []
        for k, j in enumerate(d['jeitos']):
            if BAD_J.search(j) or (l == 'pt' and re.search(r'\boye\b', j, re.I)) or (l == 'es' and re.match(r'oi \{robo\}', j, re.I)):
                tj.append(k)
        if not mot and not tj:
            continue
        idx = sorted(mot)
        rec = {"ramo": RAMO, "arq": BASE + f'todos-fora-do-limite-{l}.jsonl', "linha": i, "situacao": d['situacao'],
               "tira": idx, "porque": [mot[k] for k in idx], "tira_jeitos": tj, "sai_tudo": False}
        if len(idx) == len(d['respostas']):
            rec['ao_dono'] = 'as 10 respostas saem; a situação serve e precisa de respostas novas (ou sai por inteiro, se o dono preferir)'
        if i == 0 and l == 'pt':
            rec['ao_dono'] = 'adjetivos no masculino ("irritado", "bravo") também presumem gênero; decidir se vale trocar por forma neutra'
        out.append(rec)
        n_t += len(idx); n_j += len(tj); n_s += 1
    stats[l] = (len(L), n_s, n_t, n_j)
os.makedirs('work/esbocos/stella-estudo/colheita/conferido', exist_ok=True)
with open('work/esbocos/stella-estudo/colheita/conferido/novo6-todos-fora-do-limite.jsonl', 'w') as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(stats)
