# ESTUDO DAS RÉGUAS (voz e rosto) — ESBOCO 06/12 11:5x (dono 11:57: "estamos progredindo pouco nas réguas, precisamos estudar mais")
Fontes: THEval (CVPR 2026, avaliação de rosto falando), TTSDS2 (avaliação de voz), EmergentTTS-Eval, trabalhos com UTMOS/NISQA/DNSMOS,
semelhança de locutor (WavLM/ECAPA), emotion2vec, SyncNet (LSE-C/LSE-D), CSIM.
## Achado principal
As medidas mais usadas concordam POUCO com o ouvido/olho humano (THEval: LSE-C −0,148; LSE-D −0,255; FVD 0,289; FID 0,210); juntar
VÁRIAS medidas de dimensões diferentes (qualidade, naturalidade, sincronia) chegou a 0,870 com as notas humanas. E o SyncNet muda com
a codificação do áudio/vídeo sem diferença visível. → Confirma o nosso caminho: várias medidas + o ouvido/olho do dono como âncora +
pesos aprendidos com os vereditos dele (o placar), nunca uma medida sozinha.
## VOZ — o que temos × o que falta
Temos: palavras (Whisper), sons/sotaque (wav2vec2), ritmo e pausas, o S, ~30 números do "robótico" (medidas.py), naturalidade (UTMOS),
aprendizado com o ouvido do dono (aprende.py).
Falta: (1) SEMELHANÇA DE LOCUTOR (embedding WavLM/ECAPA, cosseno) — "soa como ele" e "não escorrega para outro robô"; (2) o "JEITO DE
FALAR": emoção por embedding (emotion2vec) — a fala do momento "falha confirmada" soa séria? (3) DISTÂNCIA DE DISTRIBUIÇÃO ao real
(como o TTSDS): comparar a NUVEM de números das falas do robô com a das vozes humanas/Claude, não fala por fala; (4) um 2º ouvinte de
naturalidade (NISQA/DNSMOS) ao lado do UTMOS; (5) um JUIZ de prosódia (modelo que ouve e diz se a ênfase/pergunta/pausa estão certas).
## ROSTO — o que temos × o que falta
Temos (regua.py): deformação, tremido, detalhe, serrilhado, nitidez da boca.
Falta: (1) IDENTIDADE (CSIM: embedding do rosto × o retrato aprovado, quadro a quadro); (2) SINCRONIA boca×voz (SyncNet LSE-C/D —
sempre com a MESMA codificação, ou o número mente); (3) DINÂMICA natural (sobrancelha, cabeça, lábios; boca PARADA no silêncio —
as dimensões do THEval); (4) óculos/armação e o aro; (5) o PERFIL da ficha (movimento pequeno e lento no Argus).
## O que muda no plano
Cada medida nova entra só se concordar com o dono (placar), como já fazemos; os pesos saem do placar; tudo grátis no PC.
