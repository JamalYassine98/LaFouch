p='work/esbocos/stella-estudo/colheita/volta-4/.d1.txt';s=open(p).read()
R='{'+'robo}'
m={"je ajuda com o preço de uma peça nova, "+R:"je necesito ayuda con el precio de una pieza nueva, "+R,
"je me explica como se calcula o preço, "+R:"je cuéntame cómo se saca el precio, "+R,
"je será que vale arredondar os preços, "+R+"?":"je ¿tú crees que conviene redondear los precios, "+R+"?",
"je acho que o preço está muito alto, "+R:"je me da la impresión de que el precio quedó alto, "+R,
"je acho que tô cobrando barato demais, "+R:"je me parece que estoy cobrando barato, "+R}
for a,b in m.items():
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
