rep = {
"e:O lente e o marco, ¿van juntos o separados no preço?": "e:¿El lente y el marco van juntos o separados en el precio?",
"e:Um desconto pra estudante, ¿combina con a loja?": "e:¿Un descuento para estudiantes combina con la tienda?",
"e:Um cliente mais velho pediu desconto, ¿qué le respondo?": "e:Un cliente mayor pidió rebaja, ¿qué le respondo?",
"e:Um professor pediu preço especial, ¿le cedo o no?": "e:Un profesor pidió precio especial, ¿le cedo o no?",
"e:O Dia das Mães chega, ¿qué hacemos de oferta?": "e:Ya llega el Día de las Madres, ¿qué hacemos de oferta?",
"e:Quero algo para o Dia dos Namorados, ¿cómo lo armamos?": "e:Quiero algo para el Día de los Enamorados, ¿cómo lo armamos?",
"e:Volta às aulas ya viene, ¿qué ofrecemos?": "e:Ya viene la vuelta a clases, ¿qué ofrecemos?",
"e:Faço uma promoção relâmpago hoje, ¿te parece?": "e:Hago una promoción relámpago hoy, ¿te parece?",
"e:A semana está fraca, ¿qué oferta sugieres?": "e:Está floja la semana, ¿qué oferta sugieres?",
"e:Um cupom pelo cadastro, ¿conviene?": "e:Un cupón por el registro, ¿conviene?",
"e:Quiero dar um cupón de boas-vindas, ¿cómo?": "e:Quiero dar un cupón de bienvenida, ¿cómo?",
"e:Venceu o cupom e a cliente quiere usarlo, ¿qué hago?": "e:Se venció el cupón y la clienta quiere usarlo, ¿qué hago?",
"e:Um cliente escreveu mal el cupón y no sirvió, ¿cómo lo arreglo?": "e:Un cliente escribió mal el cupón y no sirvió, ¿cómo lo arreglo?",
"e:Pode juntar um cupom com a promoção, ¿no?": "e:Se puede juntar un cupón con la promoción, ¿no?",
"e:Preciso cancelar um cupón agora mismo": "e:Tengo que cancelar un cupón ahora mismo",
"e:Quero apagar un cupom que salió errado, ¿cómo?": "e:Quiero borrar un cupón que salió mal, ¿cómo?",
"e:O dólar cambió y no sé se reajusto los precios": "e:El dólar cambió y no sé si reajusto los precios",
}
s = open('a1.txt').read()
for k, v in rep.items():
    if k not in s:
        print("FALTA", k)
    s = s.replace(k, v)
open('a1.txt', 'w').write(s)
