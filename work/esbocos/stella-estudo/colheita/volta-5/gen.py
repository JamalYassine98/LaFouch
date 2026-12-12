import json,re,sys,glob
P={
'pt':{
'P':(["Obrigado, senhor.","Fico contente em ouvir isso, senhor.","Agradeço, senhor.","Que bom, senhor.","Muito gentil da sua parte, senhor.","Isso me alegra, senhor."],
     ["Seguimos juntos, senhor.","Se precisar de mais, é só dizer.","Isso me dá ânimo para continuar.","É um prazer trabalhar com o senhor.","Pode contar comigo.","O que mais posso fazer agora?"]),
'C':(["Peço desculpas, senhor.","O senhor tem razão.","Lamento, senhor.","Entendo o incômodo, senhor.","Perdão, senhor.","Compreendo a sua insatisfação, senhor."],
     ["Diga como prefere e eu ajusto.","Pode me dizer onde falhei?","Quero acertar com o senhor.","Me conte o que faltou, por favor.","Vamos tentar de novo, se o senhor quiser.","Obrigado por me avisar."]),
'A':(["Que bom ouvir isso, senhor.","Entendo, senhor.","Obrigado por me contar, senhor.","Anotado, senhor.","Agradeço a franqueza, senhor.","Compreendo, senhor."],
     ["Estou aqui para o que o senhor precisar.","Pode falar à vontade.","Isso é bom de saber.","Me diga o que mais desejar.","Seguimos juntos.","Fico à disposição."]),
'CP':(["Muito obrigado pelo carinho.","Que bom ouvir isso.","Agradeço de coração.","Fico feliz com a sua mensagem.","Obrigado por dizer isso.","Isso é muito gentil."],
     ["Estou aqui para ajudar no que precisar.","Se quiser mais alguma coisa, é só falar.","Foi um gosto atender.","Conte comigo sempre.","Pode me chamar quando quiser.","Fico à disposição."]),
'CC':(["Peço desculpas pelo transtorno.","Lamento muito por isso.","Entendo a sua chateação.","Perdão pela falha.","Sinto muito que tenha sido assim.","Compreendo, e peço desculpas."],
     ["Me conte o que aconteceu e vamos ver o que dá.","Pode explicar de outro jeito que eu tento de novo.","Quero entender melhor para ajudar.","Vamos tentar novamente, se quiser.","Obrigado por avisar.","Diga com calma e eu escuto."]),
},
'es':{
'P':(["Gracias, señor.","Me alegra escuchar eso, señor.","Se lo agradezco, señor.","Qué bueno, señor.","Muy amable de su parte, señor.","Eso me da gusto, señor."],
     ["Seguimos juntos, señor.","Si necesita algo más, solo dígame.","Eso me da ánimo para continuar.","Es un placer trabajar con usted, señor.","Puede contar conmigo.","¿Qué más puedo hacer ahora?"]),
'C':(["Le pido disculpas, señor.","Tiene razón, señor.","Lo lamento, señor.","Entiendo la molestia, señor.","Perdón, señor.","Comprendo su disgusto, señor."],
     ["Dígame cómo lo prefiere y lo ajusto.","¿Puede decirme en qué fallé?","Quiero acertar con usted.","Cuénteme qué faltó, por favor.","Probemos de nuevo, si usted quiere.","Gracias por avisarme."]),
'A':(["Qué bueno escuchar eso, señor.","Entiendo, señor.","Gracias por contármelo, señor.","Anotado, señor.","Agradezco la franqueza, señor.","Comprendo, señor."],
     ["Estoy aquí para lo que necesite.","Puede hablar con confianza.","Es bueno saberlo.","Dígame qué más desea.","Seguimos juntos.","Quedo a su disposición."]),
'CP':(["Muchas gracias por el cariño.","Qué bueno escuchar eso.","Se lo agradezco de corazón.","Me alegra su mensaje.","Gracias por decirlo.","Es usted muy amable."],
     ["Estoy aquí para ayudar en lo que necesite.","Si quiere algo más, solo dígalo.","Fue un gusto atenderle.","Cuente conmigo siempre.","Puede llamarme cuando quiera.","Quedo a su disposición."]),
'CC':(["Le pido disculpas por la molestia.","Lo lamento mucho.","Entiendo su disgusto.","Perdón por la falla.","Siento mucho que haya sido así.","Comprendo, y le pido disculpas."],
     ["Cuénteme qué pasó y vemos qué se puede hacer.","Explíquelo de otra forma y lo intento de nuevo.","Quiero entenderlo mejor para ayudar.","Probemos otra vez, si quiere.","Gracias por avisar.","Dígamelo con calma y le escucho."]),
}}
def strip(s): return re.sub(r'[.!?¿¡,]+','',s).strip()
def low(s): return s[0].lower()+s[1:] if s and not s.startswith('{') else s
def derive(b,ei,oi,ol="olha, "):
    b0,b1,b2,b3,b4=b[:5]
    return [strip(b0)+", {robo}.", "{robo}, "+low(b1), strip(b2).lower(), ei+" {robo}, "+low(b3), strip(b4)+" {robo}",
            oi+" {robo}! "+b0, ol+low(b1), strip(b2)+", {robo}", "{robo} "+strip(low(b3)), strip(b4).lower()]
def build(files):
    out={'pt':[],'es':[]}
    for f in files:
        for blk in open(f,encoding='utf8').read().strip().split('\n\n'):
            L=[x for x in blk.strip().split('\n')]
            key,mood,para,apt,aes=L[0].split('|')
            idx=len(out['pt'])
            for li,lg in ((0,'pt'),(1,'es')):
                jb=[x.strip() for x in L[1+li].split(';;')]
                sp=[x.strip() for x in L[3+li].split(';;')]
                if lg=='es':
                    for a,b in (('muy bom','muy bueno'),('muito bom','muy bueno'),('muito','muy'),(' bom',' bueno'),(', viu',', eh'),('hein','eh'),('na hora','en el momento'),('deixaste','dejaste'),('beleza','belleza')):
                        jb[4]=jb[4].replace(a,b)
                jeitos=jb[:5]+(derive(jb,'ei','oi') if lg=='pt' else derive(jb,'oye','hola','mira, '))
                seen=set(jeitos[:5])
                alt=(['pues, ','bueno, ','mira, ','oye, '] if lg=='es' else ['então, ','bom, ','olha, ','pois é, '])
                for i in range(5,15):
                    c=jeitos[i];n=0
                    while c in seen or c in jeitos[:i]:
                        c=alt[n%4]+c;n+=1
                    jeitos[i]=c
                if lg=='es': jeitos[6]=jeitos[6].replace('olha, ','mira, ')
                op,cl=P[lg][mood]
                comp=[op[(idx+k)%6]+" "+cl[(idx*5+k*2+k//3)%6] for k in range(6)]
                resp=sp[:4]+comp
                out[lg].append({"oficio":"todos","categoria":"reclamacao e elogio ao robo","lingua":lg,"para":para,"situacao":key,"assunto":apt if lg=='pt' else aes,"jeitos":jeitos,"respostas":resp,"gerou":"claude-sonnet-5-5"})
    return out
if __name__=='__main__':
    o=build(sorted(glob.glob('dados-*.txt')))
    for lg in o:
        with open('todos-reclamacao-e-elogio-%s.jsonl'%lg,'w',encoding='utf8') as f:
            for d in o[lg]: f.write(json.dumps(d,ensure_ascii=False)+'\n')
    print({k:len(v) for k,v in o.items()})
