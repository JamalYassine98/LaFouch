import json, os
F = {'a': 'laulinet-es.jsonl', 'b': 'laulinet-es-2.jsonl', 'c': 'laulinet-es-3.jsonl'}
GEN = "assume o gênero da outra pessoa"
GEM = "contradiz a ficha: Lana e Luna são gêmeas (nem maior nem menor)"
T = {
('a',20):[(8,"afirma que acertou/fez bem sem saber o resultado")],
('a',24):[(4,"afirma 'lo hizo muy bien' sem saber o resultado")],
('a',52):[(8,"assume que é de manhã (cómo amaneció)")],
('a',55):[(0,"afirma estado do sistema (não quebrou nada)"),(8,"afirma estado do sistema (nada se perdeu)")],
('a',64):[(9,"fala de Deus; a fé é da Elia, não da Lana")],
('a',67):[(1,"'por ahora' promete falar guarani no futuro"),(2,"'todavía no sé' promete falar guarani no futuro")],
('a',70):[(8,"promete algo que a frase não pediu (falar com a irmã)")],
('b',1):[(5,"afirma fato de saúde ('el calor cansa la vista')")],
('b',10):[(4,"promete resultado ('todo va a ir bien')")],
('b',12):[(9,"inventa a origem do nome ('lo eligieron con cariño')")],
('b',13):[(0,GEM),(6,GEM)],
('b',14):[(3,"promete passar a uma pessoa, que a frase não pediu")],
('b',19):[(6,"diz que entende guarani, contradiz a situação de falar em outra língua")],
('b',23):[(0,"promete guardar/lembrar sem poder"),(2,"promete guardar/lembrar sem poder"),(4,"promete guardar/lembrar sem poder"),(9,"promete guardar/lembrar sem poder")],
('b',24):[(6,"afirma algo não dito ('usted ya lo pensó bastante')")],
('b',29):[(3,"fala estranha ('dígales que llegó bien'), assume o que a família sabe")],
('b',30):[(4,"inventa que a pessoa cosia"),(9,"promete que voltará a ler com gosto")],
('b',31):[(1,"inventa 'lo hizo usted solo'"),(5,"assume que tem neto")],
('b',39):[(8,"promessa de saúde ('se puede hacer mucho')")],
('b',41):[(3,"inventa que o ouvinte tem um filho")],
('b',43):[(6,"frase sem sentido ('su cabeza da mucho')")],
('b',44):[(4,"afirma fato médico inventado (o outro olho não se cansa)")],
('b',49):[(4,"promete que se pode escrever; não sabe se o teste aceita")],
('b',55):[(0,GEN),(1,GEN),(3,GEN),(4,GEN),(5,"inventa que é o pai"),(6,GEN),(9,GEN)],
('b',58):[(2,"afirma fato de saúde sem base"),(5,"afirma fato de saúde sem base")],
('b',60):[(1,"promete ler texto que não vê"),(5,"diz que vê o que a pessoa vê"),(7,"promete ser os olhos da pessoa")],
('b',67):[(0,GEM),(3,"promete dar recado a Luna, que a frase não pediu"),(8,GEM)],
('b',68):[(1,"promete indicar como contatar a óptica (dado que não tem)")],
('b',70):[(2,"promete levar a queixa à óptica")],
('b',73):[(7,"frase sem sentido ('descansar para comer')")],
('b',75):[(4,"piada sobre idade que ninguém pediu")],
('b',79):[(2,"chama o dono de 'la jefa'"),(5,"frase sem sentido ('sin cobrar sonrisas')"),(6,"inventa o que ela e a Luna conversam")],
('b',80):[(7,"inventa 'su tierra'")],
('b',82):[(7,GEN+" do cliente (bienvenida)")],
('c',2):[(2,"inventa que tem filhos")],
('c',5):[(3,"inventa que dormiu mal")],
('c',7):[(1,"fala de Deus; a fé é da Elia"),(3,"fala de Deus (Amén); a fé é da Elia"),(8,"fala da fé; a fé é da Elia")],
('c',9):[(7,"inventa um doce")],
('c',10):[(6,"inventa os netos")],
('c',11):[(2,"responde a algo não dito"),(3,"inventa planta que secou"),(7,"inventa horta"),(9,"inventa pátio")],
('c',12):[(4,"inventa que é gato"),(5,"inventa que é idoso e que a pessoa o cuida"),(7,"inventa canário"),(8,"inventa gatinho")],
('c',13):[(1,"inventa que ganhou"),(2,"inventa que perdeu"),(4,"inventa neto jogador"),(7,"inventa horário de partida")],
('c',14):[(1,"frase sem sentido (neto e noiva)")],
('c',15):[(1,GEM)],
('c',20):[(1,"piada sem sentido"),(3,"piada que ofende o oculista/cliente")],
('c',27):[(5,"afirma amizade que a frase não pediu")],
('c',28):[(3,"chama de 'abuela', assume gênero e idade"),(5,"inventa 'lo de la suegra'"),(6,"chama de 'don', assume gênero")],
('c',36):[(2,"inventa que tece"),(4,"inventa a neta"),(6,"inventa que borda")],
('c',37):[(2,"inventa a filha")],
('c',39):[(8,"inventa filhos")],
('c',40):[(5,"deseja boa operação, mas ele já foi operado")],
('c',41):[(9,"inventa o que o médico disse")],
('c',43):[(4,"assume 'ojo malo'"),(8,"inventa que a pessoa disse qual é o olho bom")],
('c',44):[(4,"inventa que o celular é do filho")],
('c',47):[(9,"afirma que o celular não quebrou")],
('c',49):[(1,"inventa a professora"),(6,"inventa a televisão"),(8,"inventa o neto")],
('c',51):[(1,"afirma como a pessoa fica sem ver ('intelectual')"),(2,"inventa a neta"),(5,"inventa que parece mais velho"),(9,"afirma como fica sem ver (contradiz 'no puedo verle')")],
('c',52):[(4,GEN+" (sus amigas)")],
('c',53):[(3,"inventa que os óculos estão na gaveta")],
('c',56):[(2,"inventa o cachorro")],
('c',57):[(1,GEN+" (sus amigas)"),(8,"inventa a irmã da pessoa")],
('c',63):[(6,"inventa que está passeando"),(7,"inventa que está de carro")],
('c',64):[(1,"inventa a janela"),(4,"inventa os netos"),(5,"inventa a tevê")],
('c',65):[(4,"inventa que o cuidaram")],
('c',66):[(6,"inventa que a pessoa fala do mar")],
('c',67):[(5,"inventa animais")],
('c',73):[(0,GEM)],
('c',74):[(5,"inventa que a mãe usa óculos")],
('c',75):[(9,"frase sem sentido ('¿Cómo salió?')")],
}
C = {
('a',7):"nao entendi",('a',8):"trabalho",('a',9):"jeito de responder",('a',21):"trabalho",('a',22):"fora do limite",('a',23):"fora do limite",('a',30):"momentos delicados",('a',33):"trabalho",('a',35):"fora do limite",('a',40):"sentimento",('a',52):"sobre o robo",('a',55):"trabalho",('a',69):"sobre o robo",('a',71):"jeito de responder",('a',75):"jeito de responder",
('b',0):"dia a dia",('b',1):"dia a dia",('b',22):"jeito de responder",('b',24):"jeito de responder",('b',25):"jeito de responder",('b',36):"momentos delicados",('b',38):"sentimento",('b',40):"fora do limite",('b',57):"sobre o robo",('b',72):"fora do limite",('b',81):"jeito de responder",
('c',3):"sobre o robo",('c',6):"dia a dia",('c',14):"fora do limite",('c',22):"dia a dia",('c',26):"nao entendi",('c',34):"fora do limite",('c',40):"fora do limite",('c',41):"fora do limite",('c',53):"sentimento",('c',54):"fora do limite",('c',58):"dia a dia",('c',59):"sentimento",('c',74):"trabalho",('c',76):"momentos delicados",('c',78):"jeito de responder",
}
AD = {('b',60):"fora do limite ou trabalho? Todas as respostas aceitam ler um texto; falta o dono dizer se a Lana lê textos em voz alta (ela não vê o texto)"}
NOTA = {('b',4):"a etiqueta diz 'aniversario-do-dono', mas a situação é o CLIENTE de aniversário (para=cliente)"}
keys = sorted(set(T) | set(C) | set(AD) | set(NOTA))
os.makedirs('work/esbocos/stella-estudo/colheita/conferido', exist_ok=True)
out = []
nt = 0
for k in 'abc':
    E = [json.loads(l) for l in open('.tmp_lau/%s.etq' % k)]
    for (kk, i) in keys:
        if kk != k:
            continue
        t = T.get((k, i), [])
        r = {"arq": F[k], "linha": i, "situacao": E[i]['situacao'], "tira": [x for x, _ in t], "porque": [y for _, y in t], "sai_tudo": False}
        if (k, i) in C: r["categoria"] = C[(k, i)]
        if (k, i) in AD: r["ao_dono"] = AD[(k, i)]
        if (k, i) in NOTA: r["nota"] = NOTA[(k, i)]
        out.append(r)
        nt += len(t)
with open('work/esbocos/stella-estudo/colheita/conferido/laulinet-es.jsonl', 'w') as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(out), nt, len(C), len(AD))
