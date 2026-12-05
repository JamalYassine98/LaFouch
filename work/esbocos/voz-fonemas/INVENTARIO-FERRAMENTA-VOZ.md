# Inventário da ferramenta de voz (ESBOCO 03/12 22:30, pedido do dono 22:25–22:27)
Retrato de HOJE, sem mexer em nada: work/stella/ferramentas/voz/ = 14 arquivos .py (1.225 linhas) + 6 réguas .json + 1 voz.
Tudo nasceu entre 30/11 e 03/12, quase tudo HOJE, um arquivo por problema — o mesmo erro do Argus no começo.

## O que é cada peça, por divisão (a divisão é a proposta: Porta · Verdade · Geração · Régua · Escolha)

| Peça | O que faz | Divisão | Lógica ou remendo | Prova de hoje |
|---|---|---|---|---|
| porta.py (198) | recebe o pedido e despacha para 9 caminhos **e também é a régua** (confere) | Porta + Régua misturadas | lógica, mas faz 2 papéis | — |
| espelho.json · espelho_es_py.json | como se fala: velocidade, pausas, "s", pergunta (pt = locutores da Rádio Câmara, humanos; es = 61 paraguaios) | Verdade | lógica (humanos) — CORRIGIDO 22:4x: o pt NÃO é a Mochi | ok |
| espelho_es.json · espelho_es_homem_ar.json | Mochi es · Argentina | Verdade | **sobras** (Mochi não serve; Argentina recusada) | — |
| dicionario_fonemas*.json | palavras com som travado (pode, acá…) | Verdade | lógica | — |
| sotaque.py | separa paraguaios de argentinos pelo "sh" | Verdade (preparo) | lógica, usado 1 vez | 61 de 166 pessoas |
| espelho_fala.py | mede uma coleção de falas e monta o espelho | Verdade (preparo) | lógica | espelho_es_py |
| fonemas.py (144) | texto → fonemas → Kokoro (voz base) | Geração | lógica + **2 remendos dentro** (`ultima_longa`, troca de letras p/ Kokoro) | — |
| desenho.py | cria o timbre por descrição (Qwen) | Geração (uma vez) | lógica, já cumpriu (Guardião) | guardiao.wav |
| troca.py (25) | põe o timbre do Guardião na voz base (Chatterbox) | Geração | lógica | semelhança 0,83–0,84 (abaixo de 0,85) |
| prosodia.py (129) | **estica cada som e redesenha o tom** igual a uma referência; **também guarda o acabamento** | Geração | **remendo** (deixou a es-8 robótica); o acabamento está no lugar errado | es-8 robótica |
| melodia.py (62) | força a subida no fim da pergunta | Geração | **remendo** (py-1 exagerou 21 semitons) | py-1 piorou |
| acabamento (dentro de prosodia.py) | volume e pico | Geração | lógica; **estava quebrado até hoje 22:20** (o limitador aumentava o som de volta = estouro) | consertado: −19,0 LUFS, pico 0,50 |
| escolhe.py (37) | gera várias versões e a régua escolhe | Escolha | lógica | escolhe-3: A ok de ouvido, "esfuerzo" robótico não visto |
| sons.py (152) | palavra por palavra: o som ouvido × o esperado | Régua · o que diz | lógica, **com falso alarme** | es7_002: reprova "a ayudar a" (a fala junta as vogais, normal em humano) |
| regua_forte.py (60) | sílaba forte | Régua · o que diz | lógica (usado pelo sons.py) | — |
| ritmo.py (76) | velocidade, pausas, "s" | Régua · como diz | lógica | ok |
| melodia da pergunta (porta) | sobe/cai no fim | Régua · como diz | lógica, mas só olha o FIM | — |
| semelhança (porta) | é a mesma voz aprovada? | Régua · com que voz | lógica | ok |
| natural.py (46) | soa humano? nota de 1 a 5 (UTMOS) | Régua · com que voz | lógica, **média da frase** | pegou o estouro da Mochi (2,96); **não pegou o "esfuerzo"** |
| pedaços (natural.py) | a mesma nota em pedaços | Régua · com que voz | tentativa de hoje 22:03 — **não funcionou**, está desligada | não pegou o "esfuerzo" |
| estudo.py (116) | mede tudo de uma fala (palavras, tons, sons) | ferramenta de estudo | lógica | — |

## O que as provas de hoje mostram
1. **A régua acerta:** volume e pico (Mochi es7_002: −18,9 LUFS, pico 0,46 = sem estouro de volume), velocidade, sons errados claros (o "atá").
2. **A régua erra para os dois lados:**
   - deixa passar: o "esfuerzo" robótico da A (nenhuma medida viu);
   - reprova o que é humano: juntar as vogais em "a ayudar a" (todo falante faz).
3. **O estouro da Mochi no headset NÃO é volume** (o volume dela está certo): é o TIMBRE gerado. Só a nota de naturalidade (2,96) viu.
4. **Peças que consertam depois** (prosodia, melodia) pioraram a voz todas as vezes.

## Resumo — três listas
**FICA (já é lógica):** porta (só como porta) · espelho_es_py + dicionários · sotaque + espelho_fala (preparo da verdade) · fonemas (sem os remendos) · troca · desenho · acabamento (consertado) · escolhe · sons + regua_forte · ritmo · semelhança · natural · estudo.
**SAI (com backup antes):** prosodia.py (o esticar/redesenhar) · melodia.py · espelho_es.json (Mochi) · espelho_es_homem_ar.json · pedaços do natural · `ultima_longa`.
**PRECISA DE LÓGICA NOVA:**
- A régua separada da porta, em 3 perguntas (o que diz · como diz · com que voz), cada uma num lugar.
- "O que diz" que aceita o que humano faz (vogais juntas entre palavras).
- "Com que voz" que ouve CADA PALAVRA comparada à mesma palavra dita por humanos — é o que falta para pegar o "esfuerzo".
- A verdade do português (espelho.json) já é humana (Rádio Câmara), mas só o espelho: falta o banco de palavras humanas do pt.
- Toda medida só entra se concordar com os casos que o ouvido do dono já julgou (A boa · "esfuerzo" ruim · "atá" · es-8 robótica · es-5 melhor).
