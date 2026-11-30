# Régua-espelho — fontes (ESBOCO 30/11 02:56)
- Fonte: Rádio Câmara (produções próprias, licença Creative Commons BY — crédito: "Rádio Câmara / Câmara dos Deputados"). Lista em fontes-radio-camara.txt.
- locs.py: janelas de 6 s com voz masculina (tom 85–150 Hz, sem música) + impressão digital da voz (Resemblyzer, MIT).
- rodada.py: agrupa por falante (cosseno 0,25) → rodada1: 32 locutores numerados num arquivo só (rodada-locutores.mp3, ~5 min). Mapa número → janelas em rodada1-mapa.json.
- O dono responde "neutro / quase / não" por número; os aprovados viram a média da régua-espelho. locutor7 (Resumo da Semana) = candidato de sotaque para o Titan (dono 02:43).
- Achado: o leitor de sons (wav2vec2) às vezes ouve "ɨ" até em locutor brasileiro → por isso comparar com a MÉDIA nativa, não com regra fixa.
- Banco MLS português: 21 de 25 leitores são de Portugal (sotaque.py).
