# O que faz uma voz soar ROBÓTICA — estudo completo (ESBOCO 03/12 22:4x, pedido do dono 22:38–22:39)
Tudo o que pode soar robótico, cada um com o NÚMERO que o mede. Nenhum número é chute: a faixa "humana" de cada um sai
dos 61 paraguaios; a coluna "suspeita" diz onde o nosso caminho (eSpeak → Kokoro → Chatterbox → acabamento) pode errar.

Uma voz tem 4 camadas, de dentro para fora: **a vibração** (a garganta) → **o tubo** (boca e nariz moldam o som) →
**o movimento** (a passagem de um som a outro) → **a música da fala** (tom, ritmo, pausas). Mais uma quinta: **as
marcas da máquina** (defeitos que só o computador faz). O robótico pode nascer em qualquer uma.

## 1. A VIBRAÇÃO (a garganta)
| # | Defeito | Como soa | O número | Suspeita no nosso caminho |
|---|---|---|---|---|
| 1 | Tom perfeito demais | "de lata", sintetizador | **jitter** (variação do tom de uma vibração para a outra, %) | baixa: Kokoro + VC costumam variar |
| 2 | Força perfeita demais | chapada, sem vida | **shimmer** (variação da força de uma vibração para a outra, %) | média |
| 3 | Tom instável / tremido | voz "quebrando", mecânica | jitter e shimmer ALTOS demais; saltos de tom > 2 semitons em 10 ms | **alta**: o VC pode errar o tom em transições |
| 4 | Limpo demais / sujo demais | metálico (alto) ou rouco (baixo) | **HNR** (quanto é tom × quanto é sopro, dB) | média |
| 5 | Rangido (voz de "fry") | arranhado no fim | **tom abaixo do piso da pessoa** + vibrações irregulares (fração de quadros com fry) | **confirmado** no "-zo" da A (cai a 60 Hz) |
| 6 | Sopro faltando | voz "plástica", sem ar | **H1–H2** (a força do 1º harmônico × o 2º: mede o quanto a voz é soprosa) e ruído nas frequências altas | média |
| 7 | Vibração que liga/desliga seca | "clique" no começo e no fim da voz | **tempo de subida e queda da vibração** (ms) nas bordas de cada vogal | alta: corte entre os pedaços do Kokoro |

## 2. O TUBO (o timbre — boca e nariz)
| # | Defeito | Como soa | O número | Suspeita |
|---|---|---|---|---|
| 8 | Timbre que "anda" dentro da frase | parece duas vozes | **semelhança por palavra** com o Guardião (hoje só medimos a frase inteira) | **alta**: o VC acerta a média e erra palavras |
| 9 | Brilho errado | abafado ou "telefone" | **inclinação do espectro** (quanto cai a força dos graves para os agudos, dB/oitava) | média |
| 10 | Vogal "borrada" | vogais parecidas entre si | **formantes F1/F2** de cada vogal e a **área do triângulo** a-i-u (humano: vogais bem separadas) | **alta**: o VC "puxa" as vogais para o meio |
| 11 | Nariz errado | fanho ou sem nasal | energia nasal (anti-formante perto de 1 kHz) no m, n, ñ | baixa |
| 12 | Agudos falsos | chiado metálico "de mp3" | energia e **regularidade acima de 6–8 kHz** (humano: ruído; máquina: listras) | **alta**: o VC gera a 24 kHz e "inventa" os agudos |

## 3. O MOVIMENTO (a passagem entre os sons)
| # | Defeito | Como soa | O número | Suspeita |
|---|---|---|---|---|
| 13 | Sopro com zumbido | s/f/z "assobiando", com tom | **periodicidade dentro do s, f, z** (humano ≈ 0: ruído puro) | **muito alta**: "esfuerzo" = e-**s-f**-ue-r-**z**-o |
| 14 | Sopro fraco ou forte demais | "s" sumido ou "s" chiando | **força e centro do sopro** (Hz) × humanos | média (já medimos o "s" no ritmo) |
| 15 | Troca de som seca | "picotado", como colagem | **velocidade da mudança dos formantes** na passagem (Hz/ms) e **saltos no espectro** entre quadros (fluxo espectral) | **alta** |
| 16 | Troca de som mole | "embolado", tudo junto | a mesma medida, lenta demais | média |
| 17 | Sons iguais em todo lugar | cada "s" igual ao outro, carimbo | **variação do mesmo som em lugares diferentes** (humano: o som muda conforme os vizinhos — coarticulação) | **alta** em Kokoro |
| 18 | "r" de máquina | r batido longo ou sem batida | **número de batidas e duração** do r/ɾ | média (ˈesfweɾso tem ɾ) |
| 19 | Ditongo quebrado | "u-e" separados em vez de "ue" | **transição contínua** de F2 no ue/ie | **alta**: "fue" em esfuerzo |

## 4. A MÚSICA DA FALA (prosódia)
| # | Defeito | Como soa | O número | Suspeita |
|---|---|---|---|---|
| 20 | Tom reto | monótono, "lendo" | **faixa de tom** (semitons) e desvio do tom | baixa (temos melodia) |
| 21 | Tom sem "descida natural" | não "acaba" a frase | **declinação** (quanto o tom desce ao longo da frase, st/s) | média |
| 22 | Micro-melodia faltando | liso demais | as **pequenas quedas do tom nas consoantes** (humano: ~1 semitom; máquina: nenhuma) | **alta** |
| 23 | Acento no lugar errado ou fraco | sotaque estrangeiro, robótico | **força + tom + duração da sílaba forte** × as fracas | média (já temos a sílaba forte) |
| 24 | Ritmo de metrônomo | todas as sílabas iguais | **nPVI** (variação de duração entre sílabas vizinhas) — humano espanhol tem um valor típico | **alta** |
| 25 | Velocidade constante | sem pressa nem calma | **variação da velocidade** dentro da frase (acelera no meio, freia no fim) | média |
| 26 | Fim de frase sem alongar | corte seco | **alongamento da última sílaba** × as outras | média |
| 27 | Pausa sem respiração | silêncio digital, "vácuo" | **o que há dentro da pausa** (humano: respiração/ar; máquina: zero absoluto) | **alta**: silêncio = zeros |

## 5. AS MARCAS DA MÁQUINA (só o computador faz)
| # | Defeito | Como soa | O número | Suspeita |
|---|---|---|---|---|
| 28 | Fase "molhada" / eco metálico | "debaixo d'água", phaser | **coerência de fase** entre harmônicos | **alta**: típico de VC |
| 29 | Variação "alisada" | voz de média, sem personalidade | **variância global** (o quanto cada medida varia na frase × humano) — o defeito clássico da voz sintética | **alta** |
| 30 | Emenda entre pedaços | degrau no som | **descontinuidade** de força/tom/espectro nos pontos de junção | média (frases geradas uma a uma) |
| 31 | Estouro / limitador | áspero no fone | pico e volume (consertado hoje: −19 LUFS, pico 0,5) | resolvido |
| 32 | Silêncio digital nas pontas | começo/fim "no vácuo" | ruído de fundo **= zero** antes/depois da voz | **alta** |
| 33 | Marca d'água | quase inaudível | o Chatterbox põe marca d'água (PerthNet, vimos no log) — medir se altera os agudos | **a verificar** |

## O que isso diz do "esfuerzo"
A palavra junta os itens mais suspeitos num lugar só: **dois sopros seguidos (s-f, item 13)**, **um ditongo (ue, item 19)**,
**um r batido (18)** e **o fim da frase com rangido (5)**. Por isso ela soa robótica e as outras palavras não.

## Como achar O número (sem escolher de cabeça)
Medir os 33 itens, palavra por palavra, em dois grupos no PC do dono: **humanos** (1.117 falas dos 61 paraguaios) ×
**máquina** (Guardião A, B e as es-5…es-8). Os números que separam os grupos com força são os candidatos; o que marcar
o "esfuerzo" e a es-8 (e não as palavras boas e a es-5) é O número. Só então entra na régua.
