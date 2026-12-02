# A MESA DE COMANDO da S.T.E.L.L.A — o laboratório (ESBOCO 02/12 09:43 — esperando o dono)
Substitui o esboço do espaço (`../mesa-globo`, v1–v3). Pedidos do dono 09:36–09:43: a aba INTEIRA da Stella azulada (o app segue no
escuro, sem o claro — 09:39/09:40); em vez do espaço sideral, uma MESA DE CIENTISTA no centro com um HOLOGRAMA; o Semp e o Titan
bem afastados do globo; a cruz NO ALTO (09:30), à frente de tudo, na cor da luz (branca), nunca muda e não é botão; os robôs virados
para a luz (opção A). AS LINHAS TÊM PROPÓSITO (09:42–09:43, aprovadas): cada robô tem um canal no tampo até o projetor (a subida é a
luz do projetor) — acesa = de pé (presença ao vivo, Fase B2) · tracejada e cinza = fora do ar (no esboço, a Laulinet) · cada pulso =
uma coisa de verdade: para o centro = ele conta algo, para fora (branco) = uma ordem do dono (no esboço, para a Lulinet) · cor =
normal (a dele) / atenção (amarelo, o Argus) / urgente (vermelho, o Titan) · grossura = quantos assuntos abertos · a linha ENTRE dois
= os dois conversando (no esboço, o Titan pedindo um número ao Argus; tocar mostra a conversa).
- `mesa.html` (three.js) · `render.py foto|video` → `saida/mesa_escuro.png` e `saida/mesa-lab_escuro.mp4` (8 s, emenda).
- ESBOÇO DE CONCEITO (visual): o montável (`mudanca.patch`, regra 11) vem depois do OK.

## v2 (dono 09:49)
- Mais espaço entre o globo e os robôs (o holograma subiu para 2,05; câmera ajustada).
- O LASER: cada vez que um pulso de dados chega ao projetor (o robô enviou algo para a Stella), um laser sobe pela luz do projetor até o
  holograma, na cor do pulso (vermelho urgente, amarelo atenção, a cor dele normal), e o holograma brilha de leve ao receber. A ordem do
  dono (pulso branco para fora) não sobe: ela sai da Stella para o robô.

## v3 (dono 09:52–10:07)
- Mais distância ainda (o holograma em 2,55).
- Sai o "tiro de laser": entram os DADOS EM SINERGIA — cada envio é um pacote que faz o caminho inteiro sem parar (do robô pela linha até a
  mesa central e, sem pausa, subindo até o globo); quando ele chega à mesa, acende um FEIXE de luz largo e suave, de baixo para cima,
  na cor do dado; o dado sobe dentro dele no mesmo ritmo e, ao chegar, o feixe se apaga devagar. A ordem do dono faz o contrário (o feixe
  acende de cima para baixo e o pacote vai até o robô). Os envios vêm numa FILA (1 s entre eles): nunca dois no feixe ao mesmo tempo.
- Os pulsos pintados na linha saíram (o dado agora é o pacote que anda); a linha fica só com o que ela diz: acesa, tracejada, grossura, cor.
- v4 (dono 10:13): o globo maior (1,4×) e o feixe de luz mais fino.
