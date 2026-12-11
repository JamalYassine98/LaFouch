# Setor VOZ do Argus (dono 30/11 01:22 · integrado 03/12 06:10)
A porta de qualidade de toda fala dos robôs. A MESMA régua no PC do dono (plantão, placa de vídeo) e na nuvem (Fase B).
DIVISÕES (desenho aprovado 03/12 22:30 · parte 1 em 03/12 22:4x; lugares.py diz onde fica cada uma):
- `porta.py` só despacha · `verdade/` como humanos falam (espelhos, dicionários, vozes/guardiao.wav, sotaque.py, espelho_fala.py)
  · `geracao/` texto → voz (fonemas, troca, desenho, prosodia+acabamento, melodia) · `regua/` só mede (confere.py = a régua inteira;
  sons, regua_forte, ritmo, natural, estudo) · `escolha.py` · `provas/`.
A voz pode ser gerada no PC ou na nuvem (Kokoro: mesma receita = mesma voz); quem garante que é a mesma é esta régua.

- `porta.py pedido.json saida/` — despacha; a régua (regua/confere.py) confere cada fala e dá o selo (SELO DADO / SEM SELO) em saida/resultado.json.
- `sons.py` (era esbocos/voz-fala/regua.py) + `regua_forte.py` — Whisper (palavras) + wav2vec2 fonético (sons).
- `ritmo.py` (era esbocos/voz-argus/medidas.py) — pausas, velocidade e o 's', na mesma medida do espelho.
- `espelho.json` — o locutor nativo (Rádio Câmara, CC BY; 72 janelas de voz masculina sem música): 10% · 50% · 90%.
- Regras (fixas): letras ouvidas × texto ≥ 0,80 · cada palavra ≥ 0,75 · MARCAS do sotaque neutro (o 'u'/'i' átono do
  fim não some, o 'é' aberto não fecha, o 'r' leve não fica forte — achadas em 03/12: A0 aprovada × v2 recusada) ·
  velocidade 3,8–5,2 sílabas/s · pausa de fim de frase até 420 ms e uma em cada ponto · nenhum 's' acima de 150 ms.
- Prova: `python3 work/stella/robos/argus/provas/parteV1_voz.py` (8 casos; amostras em setor_voz/provas/).
- No plantão: pedido {"setor": "voz", "id": "...", "audios": [{"arquivo", "texto", "esperado", "lingua"}]} em
  caixa/pedidos/, os áudios em caixa/voz/<id>/. O plantão usa o python das vozes do PC (D:\Backup LaFouch Voices\
  LaFouch-voz\venv-voz) pelo próprio Windows; na nuvem, o python da máquina.
- Falta: a régua na nuvem (imagem do stella-argus com Whisper e wav2vec2) — junto com a Fase B.
- O ESTÚDIO (10/12): pedido {"fala": {"frase", "lingua", "robo"}} → UMA fala pronta na voz nova do robô (`geracao/fala.py`: o Chatterbox no jeito de
  robos/<robô>/voz/<robô>-novo.wav → corta a sobra depois da última palavra → a régua confere as palavras → fala.wav). A voz antiga (argus.wav) não foi apagada.
- ENTENDER GENTE (11/12): a MESMA régua, a outra pergunta — `regua/confere.py entende`. No pedido da régua, o áudio com `"entender": true`
  (a fala de uma pessoa, sem texto) volta com o idioma (ou "dúvida"), as palavras, as marcas do sotaque, a melodia e o jeito de falar. O que
  a escola ainda não ensinou (qual sotaque, se é pergunta, o sentimento) sai só medido, escrito "ainda não aprendeu". Só compilado: nunca rodou.
