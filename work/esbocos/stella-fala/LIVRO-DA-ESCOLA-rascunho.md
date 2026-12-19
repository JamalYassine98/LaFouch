# O LIVRO DA ESCOLA — rascunho para o dono ler (TRACO, 19/12/2026)

_Para a Stella saber como a escola dela funciona e poder conversar sobre isso com o dono. Ainda NÃO está na memória dela: só entra depois
de o dono ler. Cada linha diz a fonte no código. As marcas: **[funciona]** = existe e roda hoje · **[parado]** = existe, mas nada o chama
sozinho · **[combinado]** = o dono e a TRACO combinaram, ainda não existe no código._

_Como foi feito: um levantamento do código inteiro da escola (só leitura). As linhas com ✔ eu conferi de novo, uma a uma, no código; as
outras vêm do levantamento e ainda faltam conferir antes de entrar na memória._

## 1. O que é a escola
- A escola é uma só: é onde o que é novo é provado antes de passar a valer. Mora em `work/stella/escola`. **[funciona]** _(fonte: casa.py, 'escola')_
- Quem aprende são duas peças diferentes, cada uma do seu jeito: o **Intelecto** (lê os livros na hora) e o **leitor da bibliotecária** (é treinado). _(fonte: cerebro/intelecto/maior.py aula(); escola/treina.py estudo_curto)_

## 2. As matérias e as aulas
- ✔ São 8 matérias, cada uma numa pasta: português, espanhol, língua certa, língua real, contexto, montar frase, limites e situação. **[funciona]** _(fonte: escola/intelecto/base/)_
- Cada aula é um arquivo com: o livro (o texto que ensina), o pedido (a pergunta), o formulário (que trava o formato da resposta), a prova e as provas paralelas (o mesmo conceito com outras frases) e os casos respondidos pelo professor. _(fonte: os .json das aulas)_
- ✔ Na conversa, o Intelecto usa SÓ a aula mais nova de três matérias: limites (o que a frase quer e se é pedido que não pode), situação (qual ficha é a da frase) e montar frase (a fala). **[funciona]** _(fonte: maior.aula)_
- Na escola, a prova de uma aula usa o livro acumulado de todas as aulas da matéria até ela. **[funciona]** _(fonte: treina.aula)_
- Matéria nova (uma pasta nova) aparece sozinha no boletim. **[funciona]** _(fonte: treina.py, aula_ao_vivo.boletim)_

## 3. Como o Intelecto aprende
- ✔ O Intelecto NÃO é treinado por dentro desde 18/12: o LoRA saiu porque fazia esquecer. Ele aprende lendo: muda o livro da aula, muda o que ele faz, na leitura seguinte. **[funciona]** _(fonte: maior.py "O MAIOR DA CONVERSA É PURO"; plantao.py)_
- ✔ Desde 19/12 ele lê e monta sabendo quem fala: a bibliotecária traz a ficha do robô (quem é, o que faz, as ferramentas, a personalidade). **[funciona]** _(fonte: bibliotecaria.quem; maior.na_mesa)_
- ✔ A dúvida é dele: confere o pedido contra a ficha ("bate / não bate") e, se escreveu o número com menos de metade de certeza, a frase sobe. Não há nota de fora. **[funciona, desde 19/12]** _(fonte: maior.gaveta, DUVIDA)_
- Quem escreve um livro novo para ele é o professor (uma sessão Claude) com o dono. O código não tem prova obrigatória para um livro entrar: hoje a regra é a receita de aula ("fica no conceito até acertar tudo"). **[combinado; sem trava no código]** _(fonte: escola/intelecto/RECEITA-DE-AULA.md)_
- O que ele ainda não sabe: montar frases elaboradas (falar de si em primeira pessoa, listar, ficar numa língua só). O livro de montar só tem exemplos curtos, e o formulário corta a fala em 260 letras. _(fonte: base/montar-frase/03-quem-fala.json; a conversa de 19/12 17:03–17:05)_

## 4. Como o leitor da bibliotecária aprende
- O leitor é o modelo pequeno que compara a frase com as fichas pelo sentido. Ele É treinado. **[funciona]** _(fonte: treina.py estudo_curto; bibliotecaria.cresce)_
- ✔ Quando juntam 30 aulas da conversa (o "bom" do dono e as dúvidas que um motor respondeu), o PC põe sozinho um estudo de 5 minutos na placa. **[funciona; rodou em 19/12 com 31 aulas]** _(fonte: ciclo.AULAS_PARA_ESTUDAR = 30; treina.APRENDE_MINUTOS = 5)_
- A trava dele: faz a prova de sempre antes e depois, nas duas línguas. Se caiu em qualquer uma, o cérebro fica com o de antes. **[funciona]** _(fonte: treina.py, a entrega)_

## 5. De onde vêm as lições
- A colheita: as situações e respostas escritas para cada robô (`escola/intelecto/colheita`). Entra na memória sozinha quando um arquivo muda. **[funciona]** _(fonte: estudo.junta_colheita; aprende.colhe; ciclo, motivo 'colheita')_
- As aulas na hora: o Intelecto ficou em dúvida, a frase subiu, o motor disse qual era a ficha — isso vira aula. O Claude sempre ensina; o Groq só quando concorda com o que o Intelecto pensou. **[funciona]** _(fonte: pede_stella.py; escada.quem_ensina)_
- O veredito do dono: "bom" faz a frase virar um jeito de dizer daquela ficha; "ruim" ensina o que não é e tira a resposta errada. **[funciona]** _(fonte: aprende.veredito)_
- Aprender com o uso: a resposta de um motor que o dono elogiou vira resposta pronta (sem número, sem consulta, sem "não sei"). **[funciona]** _(fonte: aprende.aprende_do_uso)_
- Os livros: cada linha das páginas de conhecimento com ofício vira regra na memória. **[funciona]** _(fonte: aprende.le_livros)_
- O dono ensina direto na conversa: "aprende:", "esquece:", "mudou:", "fato:". **[funciona]** _(fonte: aprende.comando)_

## 6. O Estuda (ela estudar sozinha o que não soube)
- A lista nasce dos casos da conversa: resposta ruim, frase repetida, dúvida, "não sei". **[funciona]** _(fonte: estudo.lista)_
- ✔ Quem estuda é um motor Claude (Haiku, depois Sonnet, depois Opus), só pelo plano da semana, nunca por crédito. **[funciona]** _(fonte: escada.USO, SO_PLANO)_
- ✔ Está PAUSADO desde 19/12 (gastava o plano: cada lição rodava a prova inteira duas vezes). A pausa é um arquivo no PC e segura só o Estuda: o estudo dos 30 e a colheita continuam. _(fonte: plantao.PAUSA_ESTUDA)_
- O que ele estuda não entra na memória: fica esperando na FOLHA. **[funciona]** _(fonte: estudo.faz, estado 'folha')_

## 7. A folha e a entrada
- O combinado (dono, 19/12): tudo o que é novo espera na folha; quando junta 100, o professor ensina pela escola; a escola prova antes; passou, a bibliotecária guarda pelas 4 regras. **[combinado]**
- O que existe: a folha guarda o que o Estuda produziu, e a entrada da escola sabe provar uma REGRA numa cópia da memória antes de deixá-la entrar. **[parado: nada chama sozinho]** _(fonte: estudo.folha; escola/entrada.py)_
- ✔ O que NÃO existe: o disparo aos 100; o professor ler a folha sozinho; a prova de uma FRASE ou de uma escolha de ficha (essas ficam na folha sem caminho até a memória). **[combinado]** _(fonte: não há limite de 100 no código; estudo.leu só é chamado numa prova)_

## 8. Como um estudo roda no PC e como se para
- Um estudo é um pedido na caixa do PC; o plantão o roda numa cópia do código, um de cada vez, com prioridade baixa. **[funciona]** _(fonte: central/estuda.py)_
- A Central mostra o que ela estuda agora (a aula, a pergunta, a resposta, acertos e erros) e o boletim no fim. **[funciona]** _(fonte: escola/aula_ao_vivo.py)_
- Parar: "Stella, para os estudos" na conversa, ou a Central. Para o que roda e devolve os que esperavam; nada se apaga. **[funciona; usado em 19/12 16:46]** _(fonte: estuda.para; vigia.py)_
- Pausar tudo: o escudinho do PC (Pausar · Religar). **[funciona]** _(fonte: central/stella.pyw)_
- Não existe no app um lugar para iniciar, pausar ou cancelar o estudo, nem para ligar e desligar as animações e as vozes. **[combinado: o botão da Central]**

## 9. O que eu não consegui confirmar
- A tela da Central no app: o código dela não está onde o comentário da escola aponta.
- Se algum resto do LoRA ainda existe no PC. A parte da escola que o treinava (`escola/lora.py`) continua no código, parada.
- A escola das vozes: só olhei os nomes das pastas.
