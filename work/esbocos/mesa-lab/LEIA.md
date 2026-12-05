# A MESA DE COMANDO da S.T.E.L.L.A — o laboratório (ESBOCO 02/12 09:43 — esperando o dono)
Substitui o esboço do espaço (mesa-globo, v1–v3, hoje em work/obsoletos/esbocos/mesas-superadas-02-12/). Pedidos do dono 09:36–09:43: a aba INTEIRA da Stella azulada (o app segue no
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

## v5 (dono 10:16–10:19)
- O globo e os robôs mais baixos (a órbita longe do texto); a nota curta, fora da linha "Todas as pendências".
- A cor passa de mão em mão: o dado chega à mesa → a LENTE do projetor toma a cor dele → só então acende o feixe nessa cor.
- O feixe não dá "saltos": o dado sobe como um FLUXO de pedacinhos e a Stella o COMPILA — uma faixa na cor do dado percorre a esfera de
  baixo para cima e o que já passou fica tingido, depois volta ao azul.
- SEIS ORBES, um por robô, na cor dele, nos três anéis: quando a Stella compila o dado de um robô, o orbe dele acende, cresce e dá um
  impulso; fora do ar = cinza e parado (a Laulinet); urgência = halo vermelho (o Titan).
- A fila ficou com 1,15 s entre envios; cada fase cabe antes da próxima (nunca dois no feixe nem na compilação ao mesmo tempo).

## v6 (dono 10:23)
- Mais calmo: o ciclo tem 16 s (antes 8); cada dado leva 2 s na linha, a lente toma a cor em 0,4 s, o fluxo sobe em 0,8 s.
- A compilação vai até o FIM (a faixa chega ao topo antes de sumir): as fases são independentes e cada uma cabe nos 2,3 s até a próxima.
- Sem o "salto" do orbe: ele nunca pula nem cresce de repente — brilha devagar e o ANEL por onde ele passa acende na cor dele enquanto
  a Stella o ouve, depois apaga suave.

## v7 (dono 10:29)
- O ORBE guarda o que a Stella acabou de absorver: quando a compilação daquele robô TERMINA, o orbe troca de cor, suave (0,8 s), para o tipo
  do último dado — vermelho (urgente), amarelo (atenção), a cor dele (normal) — e fica assim até o próximo. Sai o halo vermelho fixo do
  Titan (a cor do orbe já diz). A linha e o orbe dizem QUEM; o feixe diz O QUÊ (dono 10:28).

## v8 (dono 10:29–10:36)
- O que trocou de cor não eram os orbes que giram (a v7 foi desfeita: eles voltam à cor do robô, e o Titan ao halo de urgência) — são os
  PONTOS DA REDE do globo, em volta do núcleo: quando a Stella TERMINA de absorver o dado de um robô, todos trocam de cor, suave (0,8 s),
  para a cor DAQUELE robô, e ficam assim até a próxima absorção (o tipo do dado já está no feixe e na faixa). Pontos um pouco maiores e
  sem somar luz, para a cor aparecer. A absorção da v6 fica como está (dono: "ficou massa").

## v9 (dono 10:44, opção 1)
- Os SEIS ORBES que giram (não os pontos da rede: a v8 foi desfeita) começam NEUTROS (azul-claro apagado). Quando a Stella TERMINA de
  absorver o dado de um robô, o orbe DELE ganha a cor dele, suave (0,8 s) — o dado dele está guardado — e, depois de 5 s sem dado novo,
  volta ao neutro devagar. Quem não mandou nada fica neutro (Elia); fora do ar, cinza e parado (Laulinet); o Titan mantém o halo vermelho.

## v10 (dono 10:51)
- O globo não mistura cores ao absorver: a faixa passa na cor do dado e essa cor acende de leve na BORDA do globo (o miolo segue azul) e
  volta ao azul — saiu o "já compilado" tingido, que somado ao azul dava tons confusos (roxo, lilás).

## v11 (dono 10:56)
- TODOS OS ROBÔS BRANCOS: o branco é o normal (aros, linhas, orbes, feixe); só o AVISO tem cor — amarelo atenção, vermelho urgente.
- A absorção volta a ser o globo INTEIRO trocando de cor suave e voltando ao azul (a v10, só na borda, foi um erro meu de leitura).
- Os orbes: neutros → ao terminar a absorção, a cor DO DADO (branco, amarelo ou vermelho); sem o halo fixo do Titan.

## v13 (dono 11:01–11:03)
- Os robôs no AZUL DO HOLOGRAMA (o do globo); só o aviso tem cor (amarelo atenção, vermelho urgente).
- A absorção em CORRENTE, um depois do outro: lente → feixe e fluxo → faixa no globo (o globo inteiro ganha só um toque de 20% da cor e
  volta ao azul) → no FIM, o orbe ganha a cor do dado. Saíram o brilho atrás do globo (6) e o anel do orbe acendendo (7); o orbe não
  reage durante a compilação. O orbe neutro ficou apagado (o azul aceso é o dado guardado).
- render.py confere que o código da página compila (node --check) antes de abrir o navegador.
- v14 (dono 11:10): mais lenta — um RITMO só (1,5×) para tudo, ciclo de 24 s; sem o tremor do globo (o 'pulo').
- v15 (dono 11:16): a absorção começa NO INSTANTE em que o feixe toca o globo (o feixe não fica 'carregando'); a corrente ~0,7 s mais rápida.
