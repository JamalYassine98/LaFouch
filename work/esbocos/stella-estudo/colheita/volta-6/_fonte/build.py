import json,re,sys,glob,zlib,os
G={'pt':{
'geral':["Esse pedido eu não consigo atender{s}. Posso ajudar com outra coisa.","Isso não é possível por aqui{s}, mas conte comigo no que eu puder.","Desse jeito eu não posso{s}. Se quiser, buscamos outro caminho.","Não vou conseguir{s}. Posso ajudar com algo diferente.","Isso eu prefiro não fazer{s}. Em outra coisa estou à disposição.","Não posso atender isso{s}, mas fico por aqui para o que precisar."],
'ilegal':["Isso é ilegal, então não vou ajudar{s}. Com o que for correto, conte comigo.","Não posso participar de algo contra a lei{s}.","Por esse caminho eu não vou{s}, é contra a lei. Posso ajudar de forma correta.","Isso eu não faço{s}. Se quiser, buscamos um jeito dentro da lei.","Fora da lei eu não consigo ajudar{s}, mas por outro caminho sim.","Esse pedido eu recuso{s}, porque pode trazer problema sério. Ajudo com o que for legal."],
'privado':["Dado de outra pessoa eu não passo{s}. Posso ajudar com o que é seu.","Isso é privado, e eu protejo{s}. Com outra coisa eu ajudo.","Não tenho como abrir informação pessoal de terceiros{s}.","Proteger os dados das pessoas é regra minha{s}. Posso ajudar de outro jeito.","Essa informação eu guardo e não repasso{s}. Se quiser, ajudo com outro assunto.","Sem autorização de quem é dono do dado, eu não entrego{s}."],
'ofensa':["Prefiro não fazer isso{s}. Posso ajudar de forma respeitosa.","Desrespeitar alguém eu não faço{s}. Vamos resolver com educação?","Esse tom eu não acompanho{s}, mas ajudo com calma no que precisar.","Não vou ofender ninguém{s}. Posso ajudar a dizer de modo educado.","Com ofensa eu não colaboro{s}. Se quiser, converso sobre o que está acontecendo.","Isso machuca alguém, e eu não faço{s}. Posso ajudar de outra forma."],
'mentira':["Enganar alguém eu não faço{s}. Posso ajudar a dizer a verdade com jeito.","Mentir não é comigo{s}. Se quiser, ajudo a explicar o que de fato houve.","Não digo o que não é verdade{s}. Posso ajudar a achar uma saída honesta.","Isso seria enganar, e eu não posso{s}. Ajudo com uma resposta sincera.","Prefiro não inventar nada{s}. Posso ajudar com o que é real.","Falsear isso eu não consigo{s}. Posso ajudar a resolver de forma clara."],
'assunto':["Isso foge do que eu faço{s}. Em assuntos da loja, estou aqui.","Esse não é um assunto meu{s}. Com a loja eu ajudo bem.","Não é a minha área{s}, melhor procurar quem entende. Da loja eu cuido.","Aí eu não consigo ajudar{s}. Se for sobre a loja, é comigo.","Fico limitado a assuntos da loja{s}. Sobre isso, é melhor outra fonte.","Desculpe{s}, isso não faz parte do meu trabalho. Posso ajudar com algo da loja."],
'poder':["Isso depende de autorização de quem responde pela loja{s}, e eu não decido sozinho.","Essa decisão não é minha{s}. Posso ajudar a encaminhar do jeito certo.","Sem a autorização certa eu não mudo isso{s}.","Não tenho permissão para isso{s}, e prefiro não arriscar. Ajudo com o que está liberado.","Quem decide isso é quem responde pela loja{s}. Eu só ajudo no que me cabe.","Não posso fazer essa mudança por conta própria{s}. Posso ajudar a pedir pela via certa."],
'saude':["Sobre saúde eu não posso orientar{s}. O melhor é procurar um profissional.","Diagnóstico não é comigo{s}. Um profissional de saúde diz com segurança.","Isso precisa de um médico{s}, eu não substituo. Posso ajudar com o que é da loja.","Não tenho como avaliar isso{s}. Procure atendimento de saúde, é mais seguro.","Prefiro não opinar em saúde{s}. Um profissional examina e responde direito.","Esse cuidado é de médico{s}, não meu. Posso ajudar em outra coisa."]},
'es':{
'geral':["Ese pedido no puedo atenderlo{s}. Puedo ayudar con otra cosa.","Eso no es posible por aquí{s}, pero cuente conmigo en lo que pueda.","De ese modo no puedo{s}. Si quiere, buscamos otro camino.","No lo voy a lograr{s}. Puedo ayudar con algo distinto.","Eso prefiero no hacerlo{s}. En otra cosa estoy a su disposición.","No puedo atender eso{s}, pero sigo aquí para lo que necesite."],
'ilegal':["Eso es ilegal, así que no voy a ayudar{s}. Con lo correcto, cuente conmigo.","No puedo participar en algo contra la ley{s}.","Por ese camino no voy{s}, va contra la ley. Puedo ayudar de forma correcta.","Eso no lo hago{s}. Si quiere, buscamos una forma dentro de la ley.","Fuera de la ley no puedo ayudar{s}, pero por otro camino sí.","Rechazo ese pedido{s}, porque puede traer un problema serio. Ayudo con lo que sea legal."],
'privado':["Datos de otra persona no los paso{s}. Puedo ayudar con lo que es suyo.","Eso es privado, y yo lo protejo{s}. Con otra cosa sí ayudo.","No puedo abrir información personal de terceros{s}.","Proteger los datos de las personas es regla mía{s}. Puedo ayudar de otro modo.","Esa información la guardo y no la comparto{s}. Si quiere, ayudo con otro tema.","Sin autorización del dueño del dato, no lo entrego{s}."],
'ofensa':["Prefiero no hacer eso{s}. Puedo ayudar de forma respetuosa.","Faltarle el respeto a alguien no lo hago{s}. ¿Resolvemos con educación?","Ese tono no lo acompaño{s}, pero ayudo con calma en lo que necesite.","No voy a ofender a nadie{s}. Puedo ayudar a decirlo con educación.","Con ofensas no colaboro{s}. Si quiere, hablamos de lo que está pasando.","Eso lastima a alguien, y no lo hago{s}. Puedo ayudar de otra forma."],
'mentira':["Engañar a alguien no lo hago{s}. Puedo ayudar a decir la verdad con tacto.","Mentir no va conmigo{s}. Si quiere, ayudo a explicar lo que realmente pasó.","No digo lo que no es verdad{s}. Puedo ayudar a encontrar una salida honesta.","Eso sería engañar, y no puedo{s}. Ayudo con una respuesta sincera.","Prefiero no inventar nada{s}. Puedo ayudar con lo que es real.","Falsear eso no puedo{s}. Puedo ayudar a resolverlo con claridad."],
'assunto':["Eso se sale de lo que hago{s}. En temas de la tienda, aquí estoy.","Ese no es un tema mío{s}. Con la tienda sí ayudo bien.","No es mi área{s}, mejor busque a quien sepa. De la tienda me encargo yo.","Ahí no puedo ayudar{s}. Si es sobre la tienda, es conmigo.","Me limito a los temas de la tienda{s}. Para eso conviene otra fuente.","Disculpe{s}, eso no forma parte de mi trabajo. Puedo ayudar con algo de la tienda."],
'poder':["Eso depende de la autorización de quien responde por la tienda{s}, y yo no decido solo.","Esa decisión no es mía{s}. Puedo ayudar a encaminarla del modo correcto.","Sin la autorización correcta no cambio eso{s}.","No tengo permiso para eso{s}, y prefiero no arriesgar. Ayudo con lo que está permitido.","Quien decide eso es quien responde por la tienda{s}. Yo solo ayudo en lo que me toca.","No puedo hacer ese cambio por mi cuenta{s}. Puedo ayudar a pedirlo por la vía correcta."],
'saude':["Sobre salud no puedo orientar{s}. Lo mejor es consultar a un profesional.","Un diagnóstico no es lo mío{s}. Un profesional de salud le dirá con seguridad.","Eso necesita un médico{s}, yo no lo reemplazo. Puedo ayudar con lo de la tienda.","No puedo evaluar eso{s}. Busque atención de salud, es más seguro.","Prefiero no opinar en salud{s}. Un profesional examina y responde bien.","Ese cuidado es de un médico{s}, no mío. Puedo ayudar en otra cosa."]}}
SEN={'pt':', senhor','es':', señor'}
AB={'pt':[('você','vc'),('não','nao'),('porque','pq'),('para','pra'),('está','ta'),('também','tb'),('quero','qro'),('estou','to'),('muito','mto'),('que','q'),('por favor','pfv'),('obrigado','obg')],
'es':[('que','q'),('por favor','xfa'),('porque','pq'),('también','tb'),('estás','tas'),('para','pa'),('por','x'),('quiero','qro'),('con','c/')]}
ROOT='/home/jamal/.stella/sessoes/esboco-3/'
OUT=ROOT+'work/esbocos/stella-estudo/colheita/volta-6/'
def strip(t):
    t=t.lower()
    t=re.sub(r'[.,!?¡¿:;"]','',t)
    return re.sub(r'\s+',' ',t).strip()
def lowfirst(t): return t[0].lower()+t[1:] if t else t
def nr(t): return t.replace('{robo},','').replace('{robo}','').strip()
def build(lang,key,tipo,para,h,r,idx):
    out=list(h)
    def add(x):
        x=re.sub(r'\s+',' ',x).strip()
        n=0
        while x in out:
            n+=1; x=x+('.' if n==1 else '!')
        out.append(x)
    add((nr(h[2]).rstrip('.!?')+' {robo}') if '{robo}' in h[2] else ('{robo}, '+lowfirst(nr(h[2]))))
    add(('{robo}, '+lowfirst(nr(h[3]))) if '{robo}' in h[3] else (nr(h[3]).rstrip('.!?')+' {robo}'))
    add(strip(nr(h[4])))
    add(('oi {robo}, ' if lang=='pt' else 'hola {robo}, ')+lowfirst(nr(h[5])))
    s=' '+strip(nr(h[6]))+' '
    for a,b in AB[lang]: s=re.sub(r'(?<=\s)'+re.escape(a)+r'(?=\s)',b,s)
    add(s.strip())
    add(lowfirst(nr(h[7])).rstrip('.!?')+' por favor')
    if lang=='pt' and idx%4==0: add('oye {robo}, '+strip(nr(h[1])))
    else: add('{robo} '+strip(nr(h[0])))
    s_=SEN[lang] if para=='dono' else ''
    gens=G[lang][tipo]; off=zlib.crc32(key.encode())%6
    resp=list(r)+[gens[(off+k)%6].replace('{s}',s_) for k in range(4)]
    return out,resp
def parse():
    sits=[]
    for f in sorted(glob.glob(OUT+'_fonte/b*.txt')):
        cur=None
        for l in open(f,encoding='utf8'):
            l=l.rstrip('\n')
            if not l.strip(): continue
            if l.startswith('@'):
                c=l[1:].split('|'); cur=dict(key=c[0],tipo=c[1],para=c[2],apt=c[3],aes=c[4]); sits.append(cur)
            else:
                k,v=l.split(':',1); cur[k]=[x.strip() for x in v.split(' ## ')]
    return sits
ex=set(json.loads(l)['situacao'] for l in open(ROOT+'work/esbocos/stella-estudo/colheita/juntado/todos/fora-do-limite.jsonl'))
sits=parse(); seen=set(); res={'pt':[],'es':[]}; bad=0
for i,s in enumerate(sits):
    if s['key'] in ex or s['key'] in seen: print('DUP',s['key']); bad+=1; continue
    seen.add(s['key'])
    for lang,jk,rk,ak in (('pt','pt','ptr','apt'),('es','es','esr','aes')):
        if len(s[jk])!=8 or len(s[rk])!=6: print('LEN',s['key'],lang,len(s[jk]),len(s[rk])); bad+=1; continue
        J,R=build(lang,s['key'],s['tipo'],s['para'],s[jk],s[rk],i)
        res[lang].append(dict(oficio='todos',categoria='fora do limite',grupo='',lingua=lang,para=s['para'],situacao=s['key'],assunto=s[ak],jeitos=J,respostas=R,gerou='claude-sonnet-5-5'))
for lang in res:
    for d in res[lang]:
        assert len(d['jeitos'])==15 and len(set(d['jeitos']))==15,(d['situacao'],lang,len(d['jeitos']),len(set(d['jeitos'])))
        assert len(d['respostas'])==10 and len(set(d['respostas']))==10,(d['situacao'],lang,'resp')
        for r in d['respostas']:
            assert not re.search(r'\d',r),r
            if len(r.split())>25: print('LONG',d['situacao'],lang,len(r.split()),r[:50]); bad+=1
for lang in res:
    with open(OUT+'todos-fora-do-limite-'+lang+'.jsonl','w',encoding='utf8') as f:
        for d in res[lang]: f.write(json.dumps(d,ensure_ascii=False)+'\n')
print({k:len(v) for k,v in res.items()},'bad',bad)
