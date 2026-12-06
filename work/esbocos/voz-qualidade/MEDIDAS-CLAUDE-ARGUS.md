# Medidas Claude × Argus — 06/12 12:40 (ESBOCO)

62 frases iguais (31 PT, 31 ES): gravação da voz do Claude (só para medir, fica no PC em
D:\Stella\ferramentas\voz\aprendizado\espelho-claude) × Argus tomada 1 (origem antiga).
Só números aqui; nenhum áudio no projeto. Scripts: medir/medir.py e medir/analisa.py.

```

== PT (31 frases) ==   Claude | Argus | dif | Argus>Claude em
dur                 3.30     3.89    +0.59   100%
f0                148.33    98.42   -49.91     0%
f0_faixa_st        13.46     9.99    -3.48    10%
f0_var_st           4.94     3.87    -1.07    10%
silabas_s           7.40     6.18    -1.22     0%
pausa_pct          15.92    11.85    -4.08    26%
pausas              1.00     1.00    +0.00    19%
jitter              3.11     3.78    +0.67    90%
shimmer            10.39     9.07    -1.32    19%
hnr                12.44     9.25    -3.20     0%
sibilo_pct          0.45     2.12    +1.67    97%
brilho_db         -15.47   -12.40    +3.07    94%
centroide        1559.07  1400.31  -158.76    23%
F1                345.35   333.54   -11.81    42%
F2               1546.91  1453.35   -93.56    10%
queda_final_st    -11.85    -4.07    +7.78    94%
forma da melodia (correl. Claude×Argus, mesma frase): mediana 0.46  (1=idêntica, 0=nada a ver)
duração Argus/Claude: 1.17

== ES (31 frases) ==   Claude | Argus | dif | Argus>Claude em
dur                 3.62     4.06    +0.45    97%
f0                103.67    96.71    -6.96    29%
f0_faixa_st         8.15     9.84    +1.69    84%
f0_var_st           3.19     3.65    +0.46    90%
silabas_s           6.74     5.60    -1.14     3%
pausa_pct          11.29    12.12    +0.83    58%
pausas              1.00     0.00    -1.00    16%
jitter              3.46     3.61    +0.15    48%
shimmer            11.35     9.38    -1.97    10%
hnr                 9.68     9.27    -0.41    29%
sibilo_pct          0.72     2.25    +1.52    94%
brilho_db         -11.91   -11.91    -0.00    52%
centroide        1528.42  1450.04   -78.38    32%
F1                389.34   349.35   -39.99     3%
F2               1457.10  1394.01   -63.08    26%
queda_final_st     -7.00    -4.70    +2.30    77%
forma da melodia (correl. Claude×Argus, mesma frase): mediana 0.56  (1=idêntica, 0=nada a ver)
duração Argus/Claude: 1.18
```

## Leitura
- Ritmo: Argus 17% mais lento (PT 6,2 × 7,4 sílabas/s; ES 5,6 × 6,7).
- Fim de frase: Claude PT desce 11,9 semitons no final; Argus só 4,1 → frase fica "pendurada".
- Melodia PT achatada (faixa 10,0 × 13,5 st); forma da melodia parecida só 0,46 (PT) e 0,56 (ES).
- Limpeza do timbre PT: HNR 9,3 × 12,4 dB (mais rouco/soprado); jitter maior em 90% das frases.
- Chiado 4–8 kHz (S, Z, X): 4–5× mais que o Claude em ~95% das frases.
- Atenção: a voz do Claude gravada em PT (148 Hz) e em ES (104 Hz) não é a mesma — por isso a régua mede relativo.

## Ouvido virtual (06/12 12:50) — medir/ouvido.py
Três "ouvidos" prontos (grátis, CPU): VoxLingua107 (que língua/sotaque é), Whisper small
(o que entendeu e em que língua), ECAPA (quem fala / timbre).

| | Claude PT | Argus PT | Claude ES | Argus ES |
|---|---|---|---|---|
| chance de ser a língua certa (VoxLingua) | 1,00 | 0,00 | 0,86 | 0,76 |
| Whisper reconhece a língua certa | 31/31 | 8/31 | 31/31 | 25/31 |
| erro de palavras (WER) | 0,00 | 0,58 | 0,07 | 0,00 |

- Argus PT, segundo o VoxLingua: galego 15, catalão 4, português 4, occitano 2, espanhol 2, outros 4.
- Whisper no Argus PT: "Senyor, a venda no salvo. Ja sé a causa." · "Qualche cosa è so mi s'amare per un nome."
- Timbre estável: Argus consigo 0,76 (PT×ES 0,75); Claude consigo só 0,27 (a voz do Claude muda — confirma medir relativo).
- UTMOS (nota de naturalidade 1–5) não baixou daqui (403); fica para a placa do PC.

## Ouvido nas tomadas PT novas (origem PT neutra, pedidos esboco-ptref-1..3)
Frase: "Senhor, a venda não salvou. Já sei a causa."

| | Claude | Argus antigo | Argus NOVA (3 tomadas) |
|---|---|---|---|
| P(português) VoxLingua | 1,00 | 0,00–0,02 (catalão) | 1,00 · 1,00 · 1,00 |
| Whisper entendeu | certo | "Senyor Avenda no salvo" | certo nas 3 |
| sílabas/s | 6,1 | 4,6 | 4,3 · 3,9 · 3,7 |
| queda no fim (st) | −9,9 | −3,8 | −7,9 · −11,2 · −8,8 |
| chiado S/Z/X % | 0,79 | 3,29 | 5,79 · 4,46 · 5,26 |
| HNR dB | 12,1 | 10,1 | 8,4 · 10,7 · 10,4 |
| tom médio Hz | 168 | 98 | 98 · 130 · 113 |

Timbre (ECAPA): NOVA × antiga PT 0,74 · NOVA × Argus ES 0,61 · antiga × Argus ES 0,74.

## Ouvido de sotaque — fonemas (06/12 13:20) — medir/fonemas.py
Reconhecedor de fonemas (wav2vec2-xlsr-53-espeak) + o esperado do espeak-ng (pt-br / es-419).
Conta marcas de sotaque nas 31 frases de cada língua.

PT (esperado BR | Claude | Argus antigo):
- ditongo nasal ão/õe/ãe 13 | 10 | 0 · vogal nasal 33 | 16 | 0
- z sonoro (casa, causa) 36 | 23 | 6 · ʒ/ʃ (já, chave) 49 | 47 | 21
- exemplo: "durante a noite" → Argus "durante noiji ti"; "resumo" → "xeʒumu".
Tomadas NOVA: nɐ̃ʊ̃ e kaʊzɐ certos; "salvou" sai "saʊlvo" e "senhor" sai "sɨŋor" (ɨ = marca de Portugal).
Antiga: "não"→"no", "causa"→"kausa", "salvou"→"salvo".

ES (esperado es-419 | Claude | Argus):
- θ (zeta da Espanha) 0 | 25 | 17 — suspeito: pode ser confusão s/θ do reconhecedor; precisa calibrar
  com vozes nativas conhecidas antes de valer (prova antes de construir).
- ʝ (yo, llama) 7 | 0 | 0 · z, nasal 0 | 0 | 0.
Contagem de tʃ/dʒ e ɨ ainda não vale: o reconhecedor escreve "t ɨ ʃ" separado (ajustar).

## Calibração 1 das marcas PT com nativos (MLS, 06/12 13:40) — medir/calibra_pt.py
Marcas por 100 palavras, 12 falas por pessoa (MLS não diz a região; 12114 marcado "Portugal" no sotaque.json antigo).

| pessoa | tʃ/dʒ | ɨ | nasal | z | ʃ/ʒ |
|---|---|---|---|---|---|
| "Portugal" 12114 | 7,9 | 0,6 | 0,4 | 9,6 | 5,0 |
| Brasil 5739 | 0,5 | 3,6 | 2,7 | 11,6 | 6,2 |
| Brasil 10107 | 1,5 | 14,3 | 12,0 | 4,9 | 17,2 |
| Brasil 12249 | 0,9 | 10,9 | 17,0 | 10,0 | 16,7 |
| Claude (31 frases) | 1,3 | 16,8 | 8,3 | 7,3 | 13,7 |
| Argus antigo | 0,6 | 2,2 | 0,0 | 1,9 | 6,0 |
| Argus NOVA (3) | 0,0 | 3,7 | 22,2 | 11,1 | 11,1 |

Conclusão (prova antes de construir):
- VALE: nasal — todo brasileiro e o Claude têm (2,7–17); o Argus antigo tem 0,0. É a marca mais forte do "paraguaio falando português".
- NÃO VALE (ainda): ɨ — os brasileiros têm muito (o reconhecedor escreve o "i/e" reduzido como ɨ). O "sɨŋor = Portugal" de antes estava ERRADO.
- NÃO VALE: tʃ/dʒ — o reconhecedor quase nunca escreve; e o "Portugal" deu mais que os brasileiros (rótulo duvidoso).
- Uma pessoa por grupo não basta: a variação entre pessoas é maior que entre sotaques. Calibrar exige muitas vozes com o sotaque rotulado (Common Voice: campo "accents").

## Acervo Common Voice 17 com sotaque rotulado (06/12 13:50, dono: "sim, tudo que precisarem")
Fonte: HF fixie-ai/common_voice_17_0 (CC0), só falas com sotaque/variante marcados, até 20 por pessoa
(medir/baixa_commonvoice.py). Indo para D:\Stella\ferramentas\voz\dados\commonvoice-17 (pt pronto; es em partes).
- PT: 3.481 falas — Brasil (variante) 155 pessoas, Portugal 13+, Paulista 21 homens, Carioca 8, Nordeste 12, Sul 9, Mineiro 9, "neutro"/"pouco sotaque" 5.
- ES: 23 mil+ falas, 4.000 pessoas — México 988, Andino 627, España Norte 428 / Centro 325 / Sur 177 / Canarias 133, Rioplatense 379, Caribe 385, América central 261, Chile 198.
Amostras para o dono escolher o sotaque (pedido esboco-sotaque-1, troca de timbre Chatterbox VC para argus.wav):
pt-neutro (17406c73, "neutro") · pt-sp (d36c73b1, Paulista) · pt-rio (b59b5827, Carioca) · es-paraguai (939991df, rio-platense sem "sh") · es-mexico (1e27ca7f).
Calibração do ouvido (medir/sotaque_ouvido.py): rodando — 18 pessoas por região, 5 falas cada.

## Ouvido do "robótico" (06/12 14:20) — medir/robotico.py
Dono: as amostras esboco-sotaque-1 (timbre = argus.wav) "ficaram robóticas". Verdade de partida = o ouvido dele.
- NISQA-TTS (nota de naturalidade de voz sintética) NÃO serve: deu argus.wav 4,47 e os nativos reais 1,7–3,9 (pune microfone ruim, não o robô).
- Medidas que separam o robô do humano nos 5 pares nativo → convertido:
  micro-variação do tom quadro a quadro (sobe 5/5: a voz "treme" artificial), ruído chiado 2–7 kHz (sobe 4/5),
  ritmo das sílabas na energia 2–8 Hz (cai 4/5: fala mais "lisa").
- CAUSA achada: o argus.wav já é uma voz GERADA (escolhe-7: Kokoro + troca para o paraguaio-b0be). Contra a gravação real dele:
  micro-tom 0,45 × 0,35 · ruído 10,7 × 6,5 · HNR 9,4 × 11,8. Cada troca para o argus.wav herda o robô.
- Teste esboco-sotaque-2: mesmas falas com o timbre tirado da gravação REAL (paraguaio-b0be.wav). Desvio médio do nativo original:
  micro-tom +0,062 → +0,040 · ruído +2,75 → +1,67 · ritmo −0,044 → −0,008. Mais perto do humano em 3 de 4 medidas (HNR igual).

## Referências limpas (06/12 14:30) — dono: "essas vozes são péssimas referências"
O dono tinha razão: o NISQA (modelo geral, nisqa.tar) é o PORTEIRO das referências. Nota média por pessoa (homens):
Common Voice PT 2,9 (7 de 62 ≥4) · MLS PT 3,6 (7/20) · CML-TTS PT (audiolivro curado, CC BY 4.0) 4,05 (5/10) ·
Google Colômbia (estúdio, CC BY-SA) 4,61 (15/17) · Common Voice "Paraguai" (rio-platense sem sh) 3,17 (10/61).
O paraguaio-b0be (origem do timbre do Argus) é o MELHOR paraguaio: 4,94.
Pedido esboco-sotaque-3 (troca para argus.wav), só nota ≥4,5: BR CML 5417 · 8655 · 12710 · PY b0be1eb2 · 1f914d56 · 8f83c6cc · CO 4310 · 1523.
Faltam BR com região marcada E limpos (os audiolivros não dizem a região).
- 06/12 14:19 · DONO (ouvido): "limpa 6 do Paraguai é absolutamente perfeita" = fala do paraguaio REAL 8f83c6cc (Common Voice CC0,
  rio-platense sem sh, 30–39 anos, nota NISQA 4,54) + timbre argus.wav. Primeiro par de verdade da régua (nota máxima do dono).
  Não é a voz final do Argus: é a referência de JEITO DE FALAR em espanhol que o dono aprovou de ouvido.
- 06/12 14:22 · DONO: português — "não gostei de nenhum" (limpa-1..3, audiolivros CML/MLS): "sotaque estranho" + "a voz não combina".
  (Audiolivros PT misturam leitores de Portugal e não dizem a região.)
- Pedido esboco-sotaque-4: só homens BRASILEIROS do Common Voice (fora Portugal/África), NISQA ≥4,2 (15 de 166) e mais
  parecidos com o argus.wav (ECAPA): br1 9af767f6 (30–39, 95 Hz, sim 0,40) · br2 c13a4530 (Mineiro, 89 Hz) ·
  br3 4b0c2241 (40–49, 104 Hz) · br4 11725b5d (NISQA 4,86) · br5 f1252f15 (Carioca).
- 06/12 14:33 · DONO: português = br1 (9af767f6, Common Voice CC0, 30–39, grave), "mas precisa soar mais ELEGANTE".
- Teste clone: br1 (2 frases normais dele, timbre trocado para argus.wav, pedido esboco-br1-timbre) como modelo do Qwen3-TTS clone
  (esboco-br1-argus-1..3, 3 tomadas). Ouvidos escolheram 1 por frase: P(pt)=1,00 nas 9; erro Whisper 0–0,08 nas escolhidas;
  semelhança com o modelo 0,80 · 0,83 · 0,80. Frases: caixa em ordem · venda não salvou · três clientes/armações.

## Prova 1 do método PRONÚNCIA (06/12 15:30) — medir/brpt_juiz.py (régua BR×PT por palavra, protótipo)
Régua: para cada palavra, hipótese Brasil (eSpeak pt-br) × Portugal (regras: s no fim da sílaba→ʃ, e inicial átono→ɨ, i final→ɨ,
tʃ/dʒ→t/d); o ouvido de sons (CTC) diz qual explica melhor. Δ>0 = Portugal.
- Nas tomadas do Qwen (esboco-br1-argus): "está" Portugal nas 3 tomadas (dono: "exta" ✓); frase 3: Três, sobre, armações Portugal (dono ✓);
  frase 2: NÃO pegou "já sei a causa" (as regras não têm ei→ɐj nem o "a" final — falta no livro).
  O eSpeak "pt" (Portugal) sai igual ao pt-br em "está" e "sei" — as regras de Portugal têm de ser NOSSAS.
- Grafias de leitura (esboco-grafia-1..3: "istá", "di", "sêi", "cáuza", "Treis", "sôbri", "armaçõis") com o mesmo Qwen e modelo:
  a régua diz que NÃO resolveu — "está" 1,98–5,11 (antes 2,13–4,22), Três/sobre/armações seguem Portugal.
  Antes × depois enviados ao dono para conferir a régua E o método.
- 06/12 15:21 · DONO (ouvido, antes × depois): "o depois melhorou consideravelmente… tirou quase todo o resquício de Portugal" —
  as GRAFIAS DE LEITURA FUNCIONAM no Qwen. A RÉGUA PROTÓTIPO ERROU (disse que não melhorou): a hipótese "Brasil" dela é a do eSpeak
  ("e s t a"), mas o brasileiro fala "is-tá" — a régua castigou o próprio acerto. Lição: o lado "certo" do livro precisa das formas
  REAIS do Brasil (e inicial/final→i, o final→u, sei→sêi), não só a do eSpeak. Régua ainda NÃO confiável — conferir de novo nestes áudios.

## Régua BR×PT v2 + CALIBRAÇÃO DAS REGRAS com nativos (06/12 15:35) — medir/brpt_juiz2.py, medir/calibra_regras.py
v2 (formas reais do Brasil) AINDA discordou do dono: acusou "venda", "causa", "agora", "caixa" (regra do "a" final).
Calibração: 30 brasileiros × 28 portugueses do Common Voice, 6 falas cada; para cada regra, Δ = Brasil − Portugal por palavra;
"separa" = AUC (1 = separa perfeito, 0,5 = moeda, <0,5 = ao contrário):
- tʃ ("tchi" × "ti")  0,93 ✓  ·  dʒ ("dji" × "di") 0,74  ·  ei ("sêi" × "sâi") 0,65  ·  s no fim da sílaba (s × ʃ) 0,64
- "a" final 0,32 ✗ · "e" inicial 0,32 ✗ · "e" final 0,41 ✗  (os brasileiros soam "Portugal" nelas para este ouvido — por isso a régua errou)
Conclusão: palavra por palavra, com este ouvido de sons, só o tʃ é confiável; longe dos 99%. Próximo: um ouvido de SOTAQUE da frase
inteira aprendido com centenas de nativos (BR × PT), e as regras boas (tʃ, dʒ) só para apontar a palavra.

## EXAME DE AUDIÇÃO (06/12 16:40) — medir/exame_ouvido.py · juiz_wik.py
O ouvido de sons (wav2vec2-xlsr-53-espeak) NÃO estava surdo: as hipóteses das minhas regras é que eram ruins. Com as formas REAIS de cada
região do Wikcionário, nos nativos do Common Voice (~12 pessoas por lado, 6 falas):
- S: s × ʃ no fim da sílaba (paulista/sul/neutro × carioca): 0,96 ✓   · R: r do fim da sílaba (paulista ɾ × carioca ʁ/χ/h): 0,98 ✓
- T: tʃ × t (Brasil × Portugal): 0,58 ✗   · E: i × ɨ final (Brasil × Portugal): 0,64 ✗   (lv-60 não coube no disco; fica para o PC)
Juiz só com os contrastes aprovados e o NEUTRO = forma São Paulo (r tepe) senão Brasil (s sem chiado):
- frase 1: ANTES "está" chiado (Rio/Portugal) → DEPOIS limpo  = o "exta" que o dono ouviu ✓ (sem alarme falso nas outras palavras).
- frases 2 e 3: nada nos contrastes S/R — o que o dono ouviu lá ("já sei a causa", a frase 3) é de vogais/melodia, que o ouvido ainda não ouve direito.
Se juntar os fracos (T, E, palavras curtas), aparecem alarmes falsos ("senhor", "bom", "e" = Portugal) — por isso ficam de fora até passarem no exame.
