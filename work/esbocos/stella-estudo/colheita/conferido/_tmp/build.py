import json
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
R1='soa fria/estranho: usa "te" no meio de "senhor"'
CL='afirma como fato um benefício para a saúde/aprendizado (enxergar bem ajuda a aprender melhor)'
PZ='promete prazo ("em instantes") que a frase não pediu'
VER='promete buscar/verificar a informação, coisa que o robô não consegue garantir'
JUR='dá conselho jurídico (autorização escrita / combinar por escrito)'
FIN='dá opinião de preço/negócio (não é com o robô)'
EST='afirma generalização/estereótipo sobre um público como se fosse fato'
PROM='promessa solta ("não prometo nada...") que a frase não pediu; soa estranha'
GAR='garante algo sobre o estado do sistema (guardar, nunca perder, sempre possível)'
BUS='afirma como fato que um tipo de ação funciona melhor'
ACE='finge acesso a dados/material que o robô pode não ter e promete conclusões'
# (ramo, versao, [(linha,[idx],[porque])])
V4=[(0,[2],[R1]),(2,[4],[CL]),(3,[9],[PZ]),(7,[0,5],[VER,VER]),(18,[0],[CL]),(25,[0],[JUR]),(31,[0],[FIN]),(37,[4],[EST]),(38,[0,4],[EST,EST]),(41,[7],[PROM]),(45,[3],[JUR]),(47,[6],[PROM]),(53,[3],[PROM])]
V5=[(1,[7,8],['promete que toda legenda sai assim, sem o dono ter pedido','promete manter a assinatura em todas as legendas daqui em diante (estado do sistema)']),
    (3,[8],['"Já mesmo" soa errado em português']),
    (37,[7],['garantia forte ("não deixo passar") sobre lembrete que o robô pode não ter']),
    (39,[2,4],['garante que o trecho é fiel ao original; o robô não confere o livro','diz que confirma a autoria; o robô não consegue conferir']),
    (61,[2],[FIN]),(65,[7],['dá conselho de negócio sobre adiar lançamento']),
    (66,[1,3],[GAR,GAR]),(80,[7],[EST]),(82,[7],[EST]),
    (89,[0],['"valora" não existe em português (é "valoriza")']),
    (90,[4],[BUS]),(91,[0,2,4,7],[ACE,ACE,ACE,ACE]),(93,[8],[BUS]),(99,[9],[BUS]),
    (113,[8],['garante "nada se perde" no processo (estado do sistema)'])]
SKIP_ES={('v4',0),('v5',3),('v5',89)}  # o defeito é só do português (ES: 'le traigo', 'Enseguida', 'valora' estão certos)
CFG=[('v4','pc/esboco/esboco-1211-222704-333','volta-4',V4),('v5','pc/esboco/esboco-1211-232059-983','volta-5',V5)]
AODONO89='A situação diz "público exigente" (como falar/criar conteúdo), mas os jeitos 0, 11 e 12 perguntam como ATENDER cliente exigente/reclamão (atendimento). As respostas tratam como conteúdo. Mover esses 3 jeitos para uma situação de atendimento ou deixar? (o dono decide)'
out=[];stat=dict(sit=0,tiradas=0,sai=0,cat=0,dono=0,lidas=0)
for v,ramo,pasta,L in CFG:
    for lg in('pt','es'):
        rows=[json.loads(l) for l in open(D+v+lg+'.jsonl')]
        stat['lidas']+=len(rows)
        for linha,idx,pq in L:
            if lg=='es' and (v,linha) in SKIP_ES:
                if linha==0 or linha==3: continue
                idx=[]; pq=[]
            r=rows[linha]
            e={"ramo":ramo,"arq":"work/esbocos/stella-estudo/colheita/%s/semp-trabalho-%s.jsonl"%(pasta,lg),"linha":linha,"situacao":r['situacao'],"tira":idx,"porque":pq,"tira_jeitos":[],"sai_tudo":False}
            if v=='v5' and linha==89:
                e['tira_jeitos']=[0,11,12]
                e['ao_dono']=AODONO89; stat['dono']+=1
            out.append(e)
# v5 es 89: jeitos do ES -> conferir os equivalentes
print(len(out))
json.dump(out,open(D+'out.json','w'))
