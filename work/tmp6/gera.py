import json
R = "pc/esboco/esboco-1212-004428-138"
B = "work/esbocos/stella-estudo/colheita/volta-6/todos-jeito-de-responder-%s.jsonl"
L = {l: [json.loads(x) for x in open(f'work/tmp6/{l}.jsonl')] for l in ('pt', 'es')}


def e(l, i, tira=(), porque=(), tj=(), ao=None):
    d = L[l][i]
    o = {"ramo": R, "arq": B % l, "linha": i, "situacao": d["situacao"], "tira": list(tira),
         "porque": list(porque), "tira_jeitos": list(tj), "sai_tudo": False}
    if ao:
        o["ao_dono"] = ao
    return o


out = []
for l in ('pt', 'es'):
    out += [e(l, 21, [8], ["oferece ajuda no fim, contra o que o dono pediu"]),
            e(l, 26, [9], ["'vou me renovar' soa falso/estranho para o robô"]),
            e(l, 28, [3], ["pede ao dono repetir a pergunta: frio, passa a culpa a ele"]),
            e(l, 62, [2], ["afirma 'sem texto': estado do sistema que a frase não pediu"]),
            e(l, 42, tj=[13]), e(l, 43, tj=[7]), e(l, 55, tj=[9]), e(l, 75, tj=[9]),
            e(l, 81, tj=[11]), e(l, 85, tj=[3])]
    out.append(e(l, 94, tj=[11] if l == 'pt' else [7, 11]))
out += [e('es', 79, tj=[10]), e('es', 19, tj=[12]), e('es', 84, tj=[12]), e('es', 53, tj=[9])]
out.sort(key=lambda o: (o["arq"], o["linha"]))
why = {("pt", 42): "'responde com certeza' pede certeza que o robô pode não ter",
       ("es", 42): "'responde con certeza' pide certeza que el robot puede no tener",
       ("pt", 43): "'só repete se foi sim' não combina com repetir sim ou não",
       ("es", 43): "'solo repite si fue sí' no combina con repetir sí o no",
       ("pt", 55): "igual ao jeito 9 do aprendendo-português, sem dizer a língua",
       ("es", 55): "igual al jeito 9 de aprendiendo-portugués, sin decir la lengua",
       ("pt", 75): "'vê se quero resumo' confuso", ("es", 75): "'mira si quiero resumen' confuso",
       ("pt", 81): "'estou dolorido' não é dor de cabeça", ("es", 81): "'ando dolorido' no es dolor de cabeza",
       ("pt", 85): "'é isso, só que menor' confuso", ("es", 85): "'es eso, solo que menor' confuso",
       ("pt", 94): "'caibo só um minuto agora' mal formado",
       ("es", 94): "'solo tengo un minuto ahora' é outro pedido; 'límitate' mal acentuado (limítate)",
       ("es", 79): "'atendente' é português; em espanhol seria 'operador'",
       ("es", 19): "'soy lego' soa estranho", ("es", 84): "'soy lego' soa estranho",
       ("es", 53): "'buen idioma local' mal formado"}
for o in out:
    l = "pt" if o["arq"].endswith("pt.jsonl") else "es"
    if o["tira_jeitos"]:
        o["porque"] = o["porque"] + [why[(l, o["linha"])]]
out.append(e('pt', 0, ao="Todas as respostas 'para: dono' chamam de senhor/señor (COMO-SAO-OS-ROBOS.md manda); mantive. Só os 7 'cliente' não usam senhor, e estão certos. Confirmar se 'señor' vale também em espanhol."))
with open("work/esbocos/stella-estudo/colheita/conferido/novo6-todos-jeito-de-responder.jsonl", "w") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print(len(out))
