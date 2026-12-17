# A VOZ da Stella (dono 30/11 01:22 · integrado 03/12 06:10 · os nomes do circuito 14/12 16:20: era ferramentas/voz)
A fala dos robôs. Quem JULGA cada fala é o INTELECTO (cerebro/intelecto/voz) e quem ESCUTA é o OUVIDO (cerebro/ouvido) — o mesmo no PC do dono (plantão, placa de vídeo) e na nuvem (Fase B).
DIVISÕES (desenho aprovado 03/12 22:30 · parte 1 em 03/12 22:4x; lugares.py diz onde fica cada uma):
- `porta.py` só despacha · `verdade/` como humanos falam (espelhos, dicionários, vozes/guardiao.wav, sotaque.py, espelho_fala.py)
  · `geracao/` texto → voz (fonemas, troca, desenho, prosodia+acabamento, melodia) · o julgar mora no Intelecto (`cerebro/intelecto/voz/`:
  confere.py, ritmo, natural, estudo, medidas, aprende, aprendido) e o escutar no Ouvido (`cerebro/ouvido/`: sons, fortes) · `provas/`.
A voz pode ser gerada no PC ou na nuvem (Kokoro: mesma receita = mesma voz); quem garante que é a mesma é o Intelecto, que julga cada fala.

- `porta.py pedido.json saida/` — despacha; o Intelecto (cerebro/intelecto/voz/confere.py) julga COMO SOOU cada fala e dá o selo (SELO DADO / SEM SELO) em saida/resultado.json.
- o OUVIDO só ESCUTA: `cerebro/ouvido/sons.py` (era regua/sons.py) — Whisper (palavras) + wav2vec2 fonético (sons) + a língua em que soou.
- a VOZ confere O QUE FOI DITO (dono 16/12 20:29–21:22: o ouvido que mede a voz é parte da própria voz): `conferencia/dito.py` (as palavras, os sons de cada palavra, as notas e as marcas — vieram de sons.py e de confere.py) + `conferencia/fortes.py` (a sílaba forte; era regua_forte.py).
- `ritmo.py` (era esbocos/voz-argus/medidas.py) — pausas, velocidade e o 's', na mesma medida do espelho.
- `espelho.json` — o locutor nativo (Rádio Câmara, CC BY; 72 janelas de voz masculina sem música): 10% · 50% · 90%.
- Regras (fixas): letras ouvidas × texto ≥ 0,80 · cada palavra ≥ 0,75 · MARCAS do sotaque neutro (o 'u'/'i' átono do
  fim não some, o 'é' aberto não fecha, o 'r' leve não fica forte — achadas em 03/12: A0 aprovada × v2 recusada) ·
  velocidade 3,8–5,2 sílabas/s · pausa de fim de frase até 420 ms e uma em cada ponto · nenhum 's' acima de 150 ms.
- Prova: `python3 work/stella/robos/argus/provas/parteV1_voz.py` (8 casos; amostras em setor_voz/provas/).
- No plantão: pedido {"setor": "voz", "id": "...", "audios": [{"arquivo", "texto", "esperado", "lingua"}]} em
  caixa/pedidos/, os áudios em caixa/voz/<id>/. O plantão usa o python das vozes do PC (D:\Backup LaFouch Voices\
  LaFouch-voz\venv-voz) pelo próprio Windows; na nuvem, o python da máquina.
- Falta: o julgar da voz na nuvem (imagem do stella-argus com Whisper e wav2vec2) — junto com a Fase B.
- O ESTÚDIO (10/12): pedido {"fala": {"frase", "lingua", "robo"}} → UMA fala pronta na voz nova do robô (`geracao/fala.py`: o Chatterbox no jeito de
  robos/<robô>/voz/<robô>-novo.wav → corta a sobra depois da última palavra → o Intelecto confere as palavras → fala.wav). A voz antiga (argus.wav) não foi apagada.

**A VOZ GERA NA RAM E NO PROCESSADOR (16/12, dono 19:50: "o gerador de voz PODE usar RAM e processador… é uma só vez"):** o estúdio
(`geracao/fala.py: _modelo`) carrega o chatterbox-mtl no processador; a placa de vídeo fica para o Intelecto maior. Medido no PC: uma fala
curta em 16–28 s de geração (na placa eram 6–8 s). O teto de cada fala é a conta pela frase (`central/ponte_stella.py: fala_teto`). O ouvido
(`cerebro/ouvido/sons.py`) segue indo à placa só enquanto escuta a tomada.
