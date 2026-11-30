# Voz e fala dos 4 robôs (Semp, Titan, Lulinet, Laulinet) — ESBOCO 29/11 21:50

Tudo grátis, roda só no PC do dono (jamal-pc, RTX 4060 Ti 8 GB). Nada de ElevenLabs nem chave paga (regra 23).

## Ferramentas (licença boa para uso comercial)
- **Voz: Chatterbox Multilingual V3** (Resemble, código e modelo MIT; marca d'água inaudível em todo áudio). Copia um timbre de ~10 s e fala PT e ES com a MESMA voz. Resemble parou de vender em ago/2026, mas o modelo segue aberto.
- **Voz-base: Kokoro-82M** (Apache-2.0). Só serve para criar o timbre inicial de Semp, Titan e Lulinet (pm_alex, pm_santa, pf_dora, com o tom ajustado). A Laulinet usa a voz atual da Mochi (refs/laulinet-*.wav, 12 s de work/s410).
- **Boca: MuseTalk 1.5** (Tencent, código MIT; usa ~4 GB da placa; refaz só a região da boca, rosto 256 px). Peças de terceiros (whisper MIT, VAE, DWPose, face-parse) seguem as licenças delas; os dados de teste do MuseTalk são só para pesquisa — nós não usamos.
- Fora: Wav2Lip (sem licença). LatentSync 1.6 (Apache, mais bonito) pede ~18 GB e não cabe nos 8 GB.

## Vozes (fichas aprovadas)
| Robô | Ficha | Candidata A | Candidata B |
|---|---|---|---|
| Semp | masculina, jovem, calorosa, sorriso na voz | pm_alex | pm_santa um pouco mais agudo |
| Titan | masculina 35–45, grave e firme, calma | pm_santa mais grave | pm_alex bem grave |
| Lulinet | feminina 28–35, clara, elegante, "de recepção" | pf_dora | pf_dora um pouco mais grave |
| Laulinet | voz da Mochi, doce, calma, mais jovem | Mochi | — |

## Passos no PC (pasta Downloads\LaFouch-voz)
1. `1-instalar.bat` — instala Python 3.10, git, ffmpeg, as duas partes e os pesos (~20 GB, 20–40 min). Gera instalar-log.txt.
2. `2-vozes.bat` — 14 áudios de teste em saida\vozes (cada robô, A/B, PT e ES). O dono escolhe A ou B.
3. `3-fala.bat semp=A titan=B lulinet=A` — vídeo falando em saida\fala, sobre o vídeo "parado" (ida e volta, sem emenda), com 0,35 s de silêncio no fim para a boca fechar.

## Depois do teste (não feito ainda)
- Juntar com as cenas aprovadas (pensando → fala → contente) e o ritmo irregular (VIDA-SEMP.md).
- Assinatura da voz do dono (modo visita) — parte 2.
- Ligar no app só depois de "implementar" (fila 112b).

## Onde paramos (29/11 23:52)
- Instalado no PC: voz (venv-voz, placa OK), boca (venv-fala, mmpose OK), pesos do MuseTalk (1c-pesos, curl do Windows por causa do Kaspersky).
- Vozes v1 recusadas (Lulinet saiu ~170 Hz = masculina; sotaque "argentino"; palavras erradas). v2 pronta: modelos pt-br e espanhol latino, Lulinet da voz da Mochi mais grave, Titan grave, conferência com Whisper (refaz até 3x, nota ≥ 93%), dicionario.json e banco.json.
- Dono quer um robô por vez: começar com 2-voz-semp.bat (amanhã; pode ser pelo celular com o PC ligado e o app do Claude aberto).
- Sotaque paraguaio de verdade só com 15 s de uma pessoa paraguaia (com permissão) — o dono decide depois de ouvir a v2.

## 30/11 01:19 — achado: a "régua" (regua-ouvir.py)
- Whisper (palavras) + wav2vec2 fonético (sons IPA): mostra o sotaque. Kokoro e Qwen "Portuguese" falam com marcas de PORTUGAL (ɨ em "noitɨ/dɨ", s final ʃ); brasileiro = tʃi/dʒi.
- Dono odiou as vozes humanas do banco (MLS/CML-TTS); quer MANTER o timbre da voz-base original do Semp (Kokoro pm_alex, limpa, sem estouro/eco).
- Caminho em teste: fala com jeito humano nativo (Qwen3-TTS + voz humana) → conversor de timbre (Chatterbox VC) para a voz original do Semp. voz2 já saiu com "noitchi" brasileiro mas embolou palavras.
- Próximo: régua automática (palavras + marcas BR + timbre igual ao Semp + nota de naturalidade UTMOS), gerar ~10 versões e mandar só as 2 melhores.
- Créditos: CML-TTS / Multilingual LibriSpeech (CC-BY 4.0) se alguma voz do banco for usada como base de fala.

## 30/11 02:05 — régua parte 1 + calibragem
- regua.py: palavra por palavra (sons esperados × ouvidos) + sílaba forte; regua_forte.py: jeito 2 (Whisper por palavra + picos de volume).
- Calibragem (calibrar.py) em vozes naturais (4 do MLS + Mochi, 191 palavras): alarme falso de SOM 21%; de SÍLABA FORTE 36–51% (= não confiável). Conclusão: a sílaba forte ainda NÃO pode julgar nada.
- Próximo: (1) listar as palavras que dão alarme falso em voz natural e separar variação regional × ruído da régua; (2) sílaba forte com alinhador profissional (Montreal Forced Aligner, modelo pt-BR) medindo duração e tom de cada vogal; meta: alarme falso < 5% antes de usar.
- Fonemas formais do Semp aprovados como direção: v14a (dono 01:49: "melhorou muito, ainda não perfeita").
