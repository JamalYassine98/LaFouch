# Ferramenta de voz — desenho novo (ESBOCO 03/12 22:35; pedido do dono 22:25–22:29)
UMA ferramenta, com divisões, como o Argus. Base: INVENTARIO-FERRAMENTA-VOZ.md.

## Regra de ouro
**A FERRAMENTA decide, não as correções da sessão (dono 03/12 22:43–22:45).** A voz sai limpa; a ferramenta diz se está perfeita e, se não, onde. Ninguém conserta a voz à mão.
**Duas referências: a verdade (como humanos falam) e o banco de erros (o que não deve ser — a voz robótica).**
**A verdade é a voz humana.** Nenhuma medida usa a Mochi nem número inventado: cada mínimo sai de pessoas de verdade
e só entra se concordar com o que o ouvido do dono já julgou (as PROVAS).

## As divisões (work/stella/ferramentas/voz/)
```
porta.py            entrada única: pedido → divisão certa → resultado com SELO ou SEM SELO (não mede nada)
verdade/            COMO HUMANOS FALAM — preparado uma vez por língua, só lido depois
  espelho_<lingua>.json   ritmo, pausas, "s", melodia de pergunta/afirmação (es = 61 paraguaios; pt = locutores da Rádio Câmara)
  banco_<lingua>/         CADA PALAVRA dita por humanos: os sons ouvidos, a duração e a "impressão do som"
  dicionario_<lingua>.json
  prepara.py              monta espelho e banco a partir de gravações (o sotaque.py e o espelho_fala.py entram aqui)
geracao/            TEXTO → VOZ DO GUARDIÃO, sem conserto depois
  fonemas.py → kokoro (voz base) → troca.py (timbre do Guardião) → acabamento.py (−19 LUFS, pico 0,5)
  desenho.py fica guardado (cria timbre novo só quando o dono pedir outra voz)
regua/              SÓ MEDE, em 3 perguntas, cada uma num arquivo
  o_que_diz.py      cada palavra: os sons batem com o que HUMANOS dizem (o banco), não só com o dicionário
                    → aceita o que gente faz ("a ayudar a" com as vogais juntas); pega o "atá"
  como_diz.py       a frase: velocidade, pausas, melodia × espelho humano; cada palavra: duração × banco
  com_que_voz.py    timbre (semelhança com o Guardião aprovado) · limpeza (volume/pico) · naturalidade geral (UTMOS)
                    · CADA PALAVRA comparada com a mesma palavra no banco humano: fora do que humanos fazem = robótico
                    → é o que pega o "esfuerzo"
escolha.py          gera N versões (velocidades), a régua mede todas, fica a que passa em tudo com a maior naturalidade;
                    se nenhuma passa, diz ONDE falhou — nunca "conserta"
regua/erros/        O QUE NÃO DEVE SER (ideia do dono 03/12 22:41–22:42): o BANCO DE ERROS — cada fala/palavra que o ouvido do
                    dono julgou robótica (áudio + palavra + "ruim" + o motivo nas palavras dele), ao lado das boas da mesma frase.
                    A régua mede a distância dos DOIS lados: perto da verdade humana E longe dos erros conhecidos.
                    Cada erro novo que o dono ouvir entra aqui → a régua aprende e o mesmo erro NUNCA MAIS passa.
provas/             os casos que o dono já julgou de ouvido; toda mudança na régua precisa acertar TODOS
```

## As bibliotecas e acervos que já estudamos e baixamos — cada um na sua divisão (nada se perde)
| O quê | Para que serve | Divisão | Onde está |
|---|---|---|---|
| eSpeak NG (es-419) + dicionários | texto → fonemas | Geração | venv-voz (espeakng_loader) |
| Kokoro-82M | fonemas → voz base | Geração | venv-voz |
| Chatterbox VC | troca o timbre para o Guardião | Geração | venv-voz |
| Qwen3-TTS VoiceDesign | criou o Guardião por descrição (guardado para voz nova) | Geração (uma vez) | D:\Argus\ferramentas\qwen-tts |
| ffmpeg (imageio-ffmpeg) | acabamento: volume e pico | Geração | venv-voz |
| Whisper | ouve as palavras e onde cada uma começa/termina | Régua · o que diz + Verdade (banco) | venv-voz |
| wav2vec2 de fonemas (CTC) + torchaudio forced_align | ouve SOM POR SOM e alinha cada som no tempo; a "impressão do som" de cada palavra | Régua · o que diz / com que voz + Verdade (banco) | venv-voz |
| Praat (parselmouth) + librosa | tom, melodia, pausas, velocidade, "s" | Régua · como diz + Verdade (espelho) | venv-voz |
| Chatterbox VoiceEncoder | é a mesma voz do Guardião? (semelhança) | Régua · com que voz | venv-voz (ve.safetensors) |
| UTMOS (SpeechMOS, MIT) | soa humano? nota geral | Régua · com que voz | venv-voz (torch.hub) |
| Common Voice 26 Rioplatense (CC0) | 61 homens paraguaios, 1.117 falas | Verdade (espelho + banco es) | D:\Argus\vozes-paraguai |
| OpenSLR 61 (Argentina) | recusado pelo dono | sai | — |
| falas da Mochi (site) | só como CASOS das provas (erros que o ouvido achou), nunca como modelo | Provas | catalogo/media/voz |
| locutores da Rádio Câmara (CC BY) | o espelho do português (já humano) | Verdade (pt) | verdade/espelho.json |
| (falta) banco de palavras do pt | cada palavra dita por brasileiros | Verdade (pt) — parte 6 | a ver com o dono |

## As provas (a régua tem que concordar com o ouvido do dono)
| Caso | O dono disse | A régua precisa |
|---|---|---|
| escolhe-3 A | boa, mas "esfuerzo" robótico | marcar SÓ o "esfuerzo" |
| es-8 × es-5 | es-8 robótica, es-5 melhor | es-5 acima da es-8 |
| Mochi es7_007 | "atá" em vez de "acá", timbre estourado | reprovar "acá" e o timbre |
| Mochi es7_002 | timbre estourado | reprovar o timbre; ACEITAR "a ayudar a" |
| paraguaios reais | humanos | passar (a régua não reprova gente) |

## Em partes (cada uma com o dono)
1. **Arrumar sem mudar nada** — backup antes; mover cada peça para a sua divisão; mesmas notas antes e depois.
2. **Provas** — os 5 casos acima viram teste automático (hoje a régua erra 2: "esfuerzo" e "a ayudar a").
3. **Banco de palavras humanas (es)** — das falas dos 61 paraguaios: cada palavra com sons, duração e impressão do som.
4. **Régua por palavra** — o_que_diz e com_que_voz contra o banco, até as 5 provas ficarem verdes.
5. **Limpar** — sai o que o inventário marcou (prosodia, melodia, espelhos da Mochi/Argentina, pedaços, ultima_longa), com backup.
6. **Português** — o banco de palavras humanas do pt (o espelho do pt já é humano: Rádio Câmara).

Selo da voz = régua inteira sem problema + as provas verdes. Não gera nada novo até a parte 4.
