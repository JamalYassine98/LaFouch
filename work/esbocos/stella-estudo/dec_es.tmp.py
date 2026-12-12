import runpy,os
P=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"dec_pt.tmp.py"))["D"]
D={}
def copia(n):
    t,tj,sai,cat,dono=P[n]
    D[n]=(dict(t),list(tj),sai,cat,dono)
for n in P: copia(n)
def add(n,idx,porque):
    if n not in D: D[n]=({},[],False,None,None)
    D[n][0][idx]=porque
def rem(n,idx):
    D[n][0].pop(idx,None)
# o texto "gênero" não vale no espanhol (Gracias é neutro)
D[8]=(D[8][0],D[8][1],False,None,None)
add(0,8,"resuelve la mitad del sueño soa errado em espanhol")
add(5,7,"¿Cuál es la buena? é cópia do português, soa errado")
add(7,7,"¿Cuál es la buena? é cópia do português, soa errado")
add(9,8,"el recomienzo liviano é cópia do português, soa errado")
add(10,5,"que los días pasen livianos é cópia do português, soa errado")
rem(21,2)
add(22,7,"que sea liviano, solto, não se entende")
add(30,2,"que su día sea ligero é cópia do português")
add(32,2,"aquí estamos soa errado como resposta a valeu")
rem(32,3)
add(70,6,"que sea liviano, solto, não se entende")
# cliente: bienvenido/cómodo no masculino
add(65,2,"bienvenido supõe que o cliente é homem")
add(65,5,"bienvenidos no plural e masculino")
add(65,9,"sé bienvenido supõe que o cliente é homem")
add(65,4,"ponte cómodo supõe que o cliente é homem")
rem(65,8)
add(66,1,"ponte cómodo supõe que o cliente é homem")
add(66,4,"sé bienvenido supõe que o cliente é homem")
D[68][0][5]="repete a 3 (de nada / no hay de qué)"
D[68][0][7]="repete a 2 (a la orden)"
# 58 e 60 do português ficam; 58/7 não vale
rem(58,7)
