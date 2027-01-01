# A VOZ da Stella
A fala dos robôs. São três: a VOZ grava e confere o que foi dito · o OUVIDO escuta · o INTELECTO julga como soou. O desenho de cada caminho está nas páginas da voz do circuito (voz · voz_motor · voz_pedidos · voz_selo · voz_dono · voz_escola · estudio · ouvido · ouvido_escola).

**Na conversa**
- `banco_da_voz.py` dá voz à resposta: a etiqueta de cada frase, o que falta gravar, o som na nuvem.
- `motor_quente.py` (no plantão) liga, usa e aposenta o motor · `motor_da_voz.py` é o programa que fica de pé no PC · `motor_codigo.py` diz que código ele roda · `cache.py` guarda os modelos na memória.
- `pedido_de_voz.py <pedido.json> <saída>` vê o que o pedido traz, chama quem sabe e escreve `resultado.json`. Os caminhos de um pedido são os da pasta dele.
- `lugares.py` diz onde fica cada parte.

**Gravar** (`geracao/`)
- `estudio.py` é o estúdio: grava, corta a sobra, dá o acabamento, pergunta aos juízes.
- Parados, e guardados: `timbre.py` (criar a voz de um robô) · `prosodia.py` (copiar o jeito de outra fala) · `fonemas.py` e `melodia.py` (falar a partir dos sons).

**Conferir**
- `conferencia/dito.py` o que foi dito: as palavras, os sons, as marcas do sotaque, os números por extenso · `conferencia/fortes.py` a sílaba forte.
- `../intelecto/voz/como_soou.py` o selo: os oito juízes · `ritmo.py` (e a melodia) · `natural.py` (soa humano?) · `voz_medidas.py` (o robótico, palavra por palavra) · `o_tom.py` (afirmou, perguntou ou exclamou) · `o_que_o_dono_julgou.py` (o que ele aprende com o ouvido do dono) · `perfil.py` (tudo de uma fala).
- `../ouvido/sons.py` o ouvido: as palavras, os sons e a língua.

**Como gente fala** (`verdade/`)
- os espelhos, os dicionários (a correção do dono vence) e as vozes aprovadas · `como_se_diz.py` os sons de cada palavra, e a hora de cada um · `gente_de_verdade.py` como os espelhos são feitos.

**A escola da voz** (`escola/voz/`): `estuda_voz.py` a aula do dia · `ouvir_gente.py` · `a_entonacao.py` · `prova_de_ouvido.py`.

Os limites do selo: letras ouvidas × texto ≥ 0,80 · cada palavra ≥ 0,75 dos sons · nota de som humano ≥ 4 · semelhança com a voz aprovada ≥ 0,85. O que gente de verdade faz (velocidade, pausas, "s", melodia) sai dos espelhos.
Prova: `python3 work/stella/robos/argus/provas/parteV1_voz.py`.
