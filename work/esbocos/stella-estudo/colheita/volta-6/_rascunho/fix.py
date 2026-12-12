import re
p='d1.txt'
t=open(p).read()
R=[("legenda pra minha selfie, Semp","leyenda para mi selfie, Semp"),
("Semp, vídeo de unboxing, preciso a legenda","Semp, video de unboxing, necesito la leyenda"),
("Semp, video de unboxing, necesito la legenda","Semp, video de unboxing, necesito la leyenda"),
("Semp, la clienta mandó una foto, legenda?","Semp, la clienta mandó una foto, leyenda?"),
("Semp, trocadilho pra foto nova","Semp, un juego de palabras para la foto nueva"),
("Semp, juego de palabras para la foto nueva","Semp, un juego de palabras para la foto nueva"),
("legenda sin hashtags, Semp","leyenda sin hashtags, Semp"),
("legenda sem hashtags, Semp","leyenda sin hashtags, Semp"),
("duas opções de legenda, Semp","dos opciones de leyenda, Semp"),
("Semp, post fixado, preciso de texto","Semp, publicación fijada, necesito texto"),
("Semp, preciso de um recado para o WhatsApp","Semp, necesito un mensaje para el WhatsApp"),
("Semp, mensagem para a lista de transmissão","Semp, mensaje para la lista de difusión"),
("Semp, preciso de um e-mail para os clientes","Semp, necesito un correo para los clientes"),
("Semp, assunto do e-mail, ideias","Semp, ideas de asunto para el correo"),
("legenda pra minha selfie, Semp","leyenda para mi selfie, Semp"),
("Semp, necesito la legenda","Semp, necesito la leyenda"),
("Semp, a cliente mandou uma foto, legenda?","Semp, la clienta mandó una foto, leyenda?"),
("Semp, assunto do e-mail, ideias","Semp, ideas de asunto para el correo"),
("Semp, preciso de um recado para o WhatsApp","Semp, necesito un mensaje para el WhatsApp"),
("Semp, mensagem para a lista de transmissão","Semp, mensaje para la lista de difusión"),
("Semp, texto para la difusión de WhatsApp","Semp, texto para la difusión de WhatsApp"),
]
out=[]
for b in re.split(r'(?m)^(?=## )',t):
    parts=b.split('\n--\n')
    if len(parts)==4:
        for k,v in R: parts[2]=parts[2].replace(k,v)
    out.append('\n--\n'.join(parts))
open(p,'w').write(''.join(out))
