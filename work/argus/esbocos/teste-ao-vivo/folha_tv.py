from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',27)
cols=[('HOJE · Ajustes','tv_hoje_aj'),('1 · a linha nova','tv_1_aj'),('2 · o código (1 h)','tv_2_codigo'),('3 · testando','tv_3_testando'),('4 · a faixa','tv_4_faixa'),('5 · terminou','tv_5_aj_fim')]
for t in ('escuro',):   # app só escuro
    I=[Image.open('/tmp/eb/%s_%s.png'%(p,t)).convert('RGB') for _,p in cols]
    w=I[0].width;h=I[0].height;W=24+6*(w+24);H=150+h+210
    o=Image.new('RGB',(W,H),(246,244,242));d=ImageDraw.Draw(o)
    d.text((24,20),'Teste ao vivo no celular · só no LaFouch Teste · celular do dono · '+t,font=F,fill=(30,30,30))
    for k,((lab,_),im) in enumerate(zip(cols,I)):
        x=24+k*(w+24);d.text((x,84),lab,font=f,fill=(148,61,111) if k else (90,90,90));o.paste(im,(x,150))
    L=['1 Ajustes › Este aparelho ganha "Testar com o Claude" (janela de baixo, sem seta). No app oficial a linha não existe.',
       '2 O código de 6 números (vale 1 h); o dono manda na conversa. "Novo código" troca e o antigo morre na hora.',
       '3 A sessão entrou: o passo e a tela de agora; "Parar o teste" para no passo em que está. Fecha arrastando ou tocando fora.',
       '4 Durante o teste, a MESMA faixa do canal fica verde: "CLAUDE TESTANDO 12/30" — tocar nela abre a janela.',
       '5 No fim, a faixa diz "TESTE TERMINADO" e a linha mostra o resultado; o resumo e as fotos só do que deu diferente vão para a conversa.']
    for i,l in enumerate(L): d.text((24,150+h+20+i*38),l,font=f,fill=(40,40,40))
    o.save('/home/claude/lafouch/work/argus/esbocos/teste-ao-vivo/esboco_teste_ao_vivo_%s.jpg'%t,quality=84)
