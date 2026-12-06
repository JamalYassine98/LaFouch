# Régua de qualidade da voz — relatório 1 (PC, 06/12)

A voz do Claude não foi copiada nem clonada: as gravações servem só para medir e ficam só no PC
(`D:\Stella\ferramentas\voz\aprendizado\espelho-claude\`). Aqui entram só os números. Sem gasto.

## O que foi feito
1. **Gravação:** botão "Ler em voz alta" do claude.ai, som do Windows (WASAPI loopback, 48 kHz). Foram 4 blocos: texto e frases, em PT e em ES.
2. **Corte:** 63 frases cortadas e conferidas pelo Whisper; 62 ficaram.
   - Saiu "O total foi de quatro milhões…": o Whisper escreve os números em algarismos.
   - "Diecisiete." não foi ouvida sozinha.
   - **O espanhol do Claude soa da Espanha** (aviso do dono): vale para a qualidade do som, não para o sotaque nem para s/z/c/x, que seguem a régua paraguaia.
3. **Medida:** `work/stella/ferramentas/voz/regua/qualidade.py` mede, por frase:
   - entonação: faixa e desvio do tom, final da frase, palavra forte, passo do tom;
   - pausas, velocidade e estalos;
   - o resto da `medidas.py`.
   As faixas do Claude (p10/p50/p90) estão em `regua/espelho_qualidade_pt.json` e `_es.json`.
4. **Argus nas mesmas frases:** Qwen3-TTS, clone do argus.wav. Foram 3 tomadas por frase (186 no total) e ficou a melhor pela régua (`confere`: menos problemas, depois mais natural), com o acabamento (−19 LUFS).

## Claude × Argus (62 frases de cada)
AUC = quanto o número separa os dois. 0,5 não separa; perto de 0 ou de 1 separa bem. Gráficos: `separa_pt.svg` e `separa_es.svg`.

| Número | PT Claude | PT Argus | ES Claude | ES Argus | Leitura |
|---|---|---|---|---|---|
| Final certo (pergunta sobe, afirmação cai) | 90 % | **47 %** | 84 % | **66 %** | o Argus não "fecha" a frase |
| Queda no fim (semitons) | −5,8 | **−1,0** | — | — | mesma coisa: o fim fica no ar |
| Fundo (ruído, dB) | −57 | **−46** | −59 | **−47** | o Argus tem um chiado 11 dB mais alto |
| Sílabas por segundo | 6,7 | 5,8 | 6,8 | 5,5 | o Argus é mais lento |
| Brilho dos agudos (lisura / centro do s) | 0,39 / 5,7 kHz | 0,29 / 3,5 kHz | 0,40 / 5,5 kHz | 0,28 / 3,7 kHz | o Argus soa mais abafado |
| Faixa do tom (semitons) | 11,9 | 9,1 | 7,3 | 9,4 | PT: o Argus é mais plano; ES: o contrário |
| Relevo (palavra forte) | 3,34 | 3,37 | 2,89 | 3,17 | igual |
| Pausas no meio, estalos | 0 | 0 | 0 | 0 | igual (frases curtas) |

**Números que NÃO servem de régua:**
- **Tom médio** (149 × 101 Hz): é a identidade da voz, não a qualidade.
- **UTMOS** ("natural"): dá nota MAIOR ao Argus (4,0 × 3,4). Ele não enxerga o que separa os dois, então não pode ser o juiz sozinho.
- **Shimmer, H1–H2, inclinação:** mudam com o caminho da gravação do Claude (loopback, compressão) e com o tipo de voz.

## Candidatos à régua de qualidade (esperando o ouvido do dono)
1. Final da frase: a afirmação cai e a pergunta sobe. Faixa do Claude: queda de −5,8 st (p50).
2. Fundo ≤ −55 dB.
3. Velocidade de 6 a 7 sílabas/s.
4. Brilho dos agudos (lisura ≥ 0,35).

O teste às cegas (8 pares, `teste-cego.html` no PC) diz quais desses o ouvido confirma. Só esses entram no `confere.py`, iguais para os seis robôs.
