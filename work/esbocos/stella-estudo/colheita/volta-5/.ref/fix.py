import json, re
m = {"quero ver a simulação do desconto antes de aplicar, {robo}": "quiero ver la simulación del descuento antes de aplicarlo, {robo}",
"desconto só para um produto, não para todos": "descuento solo para un producto, no para todos",
"desconto por indicação, ¿se puede, {robo}?": "descuento por recomendación, ¿se puede, {robo}?",
"não quero vender abaixo do custo, ¿cómo lo cuido, {robo}?": "no quiero vender por debajo del costo, ¿cómo lo cuido, {robo}?",
"este gasto não sei onde vai, {robo}": "este gasto no sé dónde va, {robo}",
"não sei qual conta pagar primeiro, {robo}": "no sé qué cuenta pagar primero, {robo}",
"paguei em dinheiro e não pedi recibo, {robo}": "pagué en efectivo y no pedí recibo, {robo}",
"{robo} os robôs deram opiniões diferentes, qué hago": "{robo} los robots dieron opiniones distintas, qué hago",
"{robo} esta decisão eu tomo sozinho": "{robo} esta decisión la tomo yo solo",
"{robo} uma decisão que afeta a equipe, cómo la manejo": "{robo} una decisión que afecta al equipo, cómo la manejo",
"{robo} lembra daquela decisão que tomei": "{robo} recuerdas aquella decisión que tomé",
"{robo} a decisão deu errado": "{robo} la decisión salió mal",
"{robo} vamos revisar as decisões do trimestre":"{robo} vamos a revisar las decisiones del trimestre",
"{robo} a decisão deu certo": "{robo} la decisión salió bien"}
p = '../titan-trabalho-es.jsonl'
out = []; n = 0
for l in open(p, encoding='utf8'):
    d = json.loads(l)
    for i, j in enumerate(d['jeitos']):
        if j in m:
            d['jeitos'][i] = m[j]; n += 1
    assert len(set(d['jeitos'])) == 15
    out.append(json.dumps(d, ensure_ascii=False))
open(p, 'w', encoding='utf8').write("\n".join(out) + "\n")
print(n)
for l in open(p, encoding='utf8'):
    for j in json.loads(l)['jeitos']:
        if re.search(r'senhor|você|ção\b|ões\b|\bnão\b|decisão', j): print('resta:', j)
