# Aro 3D do Argus — como fazer (o que aprendemos, 01–02/12/2026)

As aprovações (o quê e quando) moram na lista viva (docs/FALTA-APROVAR-15-11.md, 01/12 09:20 → 02/12 00:01).
Aqui fica só **como** se faz e **por quê**: para refazer, consertar ou fazer um rosto novo sem reaprender.

## 1. As peças (tudo em camadas, 0 crédito depois de pronto)
- **Cabeça**: vídeo do Flow do Argus SEM aro (retrato aprovado `mesa-stella/retratos/169/argus-sem-aro.jpg`).
- **Metal**: a foto do aro aprovado sem os olhos (`flow/metal-flow-original.png`), PARADA — aro liso girando não muda.
  A luz dos olhos que o Flow deixou pintada no metal é tirada por `limpar_metal.py` e vira o reflexo que anda com o olho (1,5×).
- **Olho**: CONTORNO do Flow + ÍRIS = olho aprovado − contorno (pixel por pixel). A íris fica numa bola invisível que gira (`olho.py`).
  Cores verde/amarelo/vermelho: imagens do Flow, íris de cada uma pela mesma subtração.
- **Régua 3D única**: `aro3d.html` (GEO) diz onde cada olho está a cada quadro e se está na frente ou atrás da cabeça.
- **Máscara**: sai de cada quadro (`camadas.mascara`) — o aro passa atrás do cabelo de verdade.
- **Luz**: soma suave numa regra só (`camadas.luz_suave`, `camadas.fonte_de_luz`; tom do halo do olho, não a média).

## 2. A corrente (aprovada 01/12 23:32): cabeça → aro → olho → luz
Tudo no MESMO quadro, sem atraso. `rosto.py`:
1. **Pose da cabeça** = UM movimento rígido 3D (Kabsch: giro + deslocamento, sem escala) dos pontos FIRMES do MediaPipe
   (`RIGIDOS`: testa, nariz, têmporas). Nada de sobrancelha, olhos ou boca — eles se mexem sozinhos e entortam a medida.
2. **Onde o aro é preso**: no quadro 0 (= retrato aprovado), no alto do crânio (silhueta contra o fundo), no eixo
   `EIXO = 0.68` da largura do crânio atrás da testa (medido uma vez nas viradas). Sem mudar de tamanho nunca.
3. **Virada (yaw)** soma no giro do aro. **Inclinação (roll)** inclina o aro. **Assentir (pitch)** NÃO entra:
   a medida pula até ±4° e o aro tremeria; o aro só sobe/desce com o crânio.
4. **Fundo**: o fundo vazio de CADA vídeo (mediana dos quadros onde o ponto é fundo), alisado.
5. Por dentro do aro: o calmo aprovado (`vida.roteiro_calmo`) ou um comportamento (`comportamentos.py`).

Rodar um rosto: entrada `flow/rostos/<nome>-flow.mp4` →
```
python3 rosto.py <nome>
```
saída `saida/rosto_<nome>_lado.mp4` (Hoje × Proposta lado a lado).
- **Calmo vivo (12/12, dono 23:39 "quando está calmo está literalmente parado")**: a cabeça é o retrato aprovado animado de graça pelo
  setor gesto (LivePortrait, `"regiao": "all", "laco": 20` — ver `work/stella/ferramentas/gesto/LEIA.md`) com o `parado.mp4` da identidade;
  o gesto.mp4 vira `flow/rostos/calmo-gesto.mp4` e `python3 rosto.py calmo` monta o aro (o lado a lado usa o Hoje `vida_calmo_20s.mp4`).
  No PC (sem a nuvem): `.venv` própria ao lado (numpy, opencv, scipy, pillow, mediapipe, imageio-ffmpeg), o modelo em `modelos/`,
  o libGLESv2 tirado do .deb para `.venv/syslib` (LD_LIBRARY_PATH) — tudo fora do git.

## 3. Google Flow — lições (custaram créditos)
- **Imagem custa 0 crédito** (Nano Banana Pro / 2.1). Vídeo: 360p ≈ 3 créditos a cada 3 s; 720p ≈ 3 créditos/s (8 s = 24).
  Testar em imagem e em 360p antes de gastar 720p.
- Modelo dos rostos: **Omni 1.2 Flash**, modo Frames, 16:9, 8 s.
- **Início = Fim = retrato aprovado** em toda cena: senão a cabeça sobe e o vídeo não emenda.
- O Flow **só vira a cabeça para a esquerda da tela**. Espelhar NÃO serve: inverte o cabelo e a luz.
  Para virar à direita: gerar de graça uma IMAGEM dele já virado à direita e usá-la como Fim.
- Os óculos dele já têm as hastes inclinadas no desenho: a inclinação do aro tem que vir só da cabeça, nunca dos óculos.
- Filtro de "pessoa famosa": escrever "digital character" no pedido.
- Baixar o vídeo: pegar `video.currentSrc` na página e baixar com curl no PC.
- Créditos são por conta (lafouch.eyewear, jamalaliyassine…): planejar a cena inteira numa conta só para não sobrar picado.
- Para o metal e o olho, pedir peça isolada em fundo preto, grande e nítida; diminuir depois.

## 4. Pendente
- **Negando** e **Virando-direita**: refazer no Flow quando os créditos renovarem (28–29/12).
  Negando = balanço curto para os dois lados, Início = Fim = retrato aprovado.
  Virando-direita = Fim numa imagem dele virado à direita (feita de graça). O Negando atual está em obsoletos.
- Os outros 6 rostos estão prontos pela corrente.
