# O APRENDIZADO · uma escola para todas as funções (1ª versão, ESBOCO 13/12/2026 20:1x, para o dono corrigir)

O que o dono já decidiu (13/12 19:25–19:49):
- as cinco ferramentas fazem bem o trabalho delas, mas hoje é preciso ensinar cinco vezes a mesma coisa;
- uma escola só, uma lição vale para todas as funções;
- cada sentido guarda o que aprendeu no seu caderno, e o neutro da voz nunca é poluído;
- primeiro o entender comum, depois o som;
- a placa treina um ensinamento por vez.

Esta versão é feita SÓ com o que já existe:
- a escola: `escola/estudo.py` (a fila, a rodada e a regra "a lição só entra se a prova da área não piorar"), `escola/placar.py` e `escola/medir.py`;
- a memória: `memoria/aprende.py` (o caso, o veredito, a lição pendente → provada → aprovada);
- a voz: `regua/aprende.py` (o banco de erros) e `regua/ouvido.py`;
- a colheita;
- o treino do leitor (`work/esbocos/stella-estudo/leitor-treino`).

## 1 · Uma lição, um formato

Toda lição, de qualquer matéria, tem o mesmo formato — o que as lições da memória já têm, com a matéria a mais:

| campo | o que é |
|---|---|
| matéria | entender · montar · ouvir · expressar · escada |
| o quê | o que se aprendeu (um fato, um padrão, um corte, um modelo treinado) |
| de onde | o material (a colheita, as vozes, a verdade) ou o veredito do dono (o caso) |
| a prova | como se mede (o gabarito guardado, a régua, a prova da área) |
| estado | pendente → provada (passou na prova) → aprovada (o dono) → aposentada ("Argus, mudou: …") |

## 2 · As matérias: o que cada uma aprende, com o quê, e como se mede

| Matéria | Quem aprende | O material | A prova (o gabarito) | Usa a placa? |
|---|---|---|---|---|
| **1 · Entender** (a base) | o leitor → vira o ENTENDER COMUM | a colheita (as situações, os jeitos de dizer) + as conversas reais | os 20% guardados (`medir.py`, a prova justa) | sim (o treino da base, a outra sessão já está nela) |
| **2 · Montar** | a junção | as respostas da colheita + o que o dono aprovou nas conversas | o dono julga a resposta (o caso) | não |
| **3 · Expressar** | o gerador (a voz, o gesto) | a verdade da voz (o neutro, os paraguaios, o áudio-modelo de cada robô) | a régua da voz + o ouvido do dono (bom · ruim, por palavra) | sim |
| **4 · Ouvir** | o ouvido (ouvir gente) | vozes de gente com o sotaque NOMEADO (a lista de sotaques que já existe) | as palavras certas apesar do sotaque, a língua e o sentimento | sim |
| **5 · Escolher o motor** | a escada | os casos (subiu ou não) e a amostra conferida pelo degrau de cima | o placar 'escada' (já existe) | não |

## 3 · O veredito do dono: uma porta só

Hoje há dois caminhos:
- o "bom · ruim" da CONVERSA: a mensagem seguinte do dono julga a anterior (`aprende.veredito`);
- o "bom · ruim" da VOZ, por palavra (`regua/aprende.ensina`, pelo atalho VOZ.bat do PC).

Proposta: UMA porta. O veredito vira um caso com a matéria escrita nele, e a escola o põe na matéria certa:
- a resposta inteira → montar;
- uma palavra da voz → expressar;
- "não era isso que eu disse" → ouvir ou entender.

O banco de erros da voz e o ouvido aprendido continuam fazendo o que fazem. Só passam a ler os casos da matéria expressar, em vez de um banco à parte.

## 4 · Como uma lição de um passo chega aos outros: pela FICHA

É aqui que se ensina uma vez só. O entender produz a ficha da frase, e a ficha atravessa o cérebro inteiro até a saída:

```
entender (aprende "é pergunta", "está irritado", "fala com o cliente")
   → a ficha ganha: pergunta · sentimento · para quem
   → a memória e a escada já usam a ficha (o peso, a ordem)
   → o montar usa o sentimento para o tom das palavras
   → o EXPRESSAR recebe a ficha: a pergunta sobe no fim, o sentimento muda o jeito de falar
```

Hoje o estúdio recebe só a frase, a língua e o robô. Ele passa a receber a ficha. Assim o "é pergunta", aprendido uma vez no entender, chega à voz sem uma segunda aula.

## 5 · Quando a escola termina

Cada matéria tem uma META, e o placar diz a nota de hoje (o placar único, com a matéria no campo 'de'). A escola termina quando as cinco passam da meta. As metas são do dono; estas são só exemplos para ele corrigir:
- entender: certo ≥ X% nas frases nunca vistas, errando no máximo 5% (hoje: 30% → a base treinada 66%);
- expressar: N falas seguidas aprovadas pelo dono, todas passando na régua;
- ouvir: as palavras certas em Y% das falas com sotaque, e a língua certa sempre.

## 6 · A ordem das aulas na placa (um ensinamento por vez)

1. **Entender:** a base comum. Está em andamento na outra sessão.
2. **Expressar:** a voz recebe a ficha (o tom pela pergunta e pelo sentimento). É o que falta para a voz ficar perfeita.
3. **Ouvir:** os sotaques e o sentimento de quem fala.

Montar e escolher o motor não usam a placa: aprendem o tempo todo, pelos casos.

## 7 · A proteção do neutro, escrita no código

- O caderno da voz (a verdade, os limites que o dono ensinou, a voz de cada robô) só recebe da matéria expressar, e só com o veredito do dono.
- A matéria ouvir não pode escrever ali: a porta de guardar recusa.
- Todo sotaque aprendido entra com o NOME dele, nunca como "o certo".

## O que o dono precisa decidir

1. As metas de cada matéria (o "quando termina").
2. Depois do entender: a voz primeiro (a ordem acima) ou ouvir gente primeiro?
3. O "bom · ruim" da voz continua no atalho do PC, ou passa para o chat do app, como o da conversa?
