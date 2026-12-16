# Estudo: crachá + pulseira ou um crachá só (dono 15/12 22:47)

Palavras do dono: "proponho fazer um estudo aprofundado, o que vale mais a pena, um crachá + pulseira, como você cita, ou se um
unico crachá. Eu ainda não vejo diferença nenhuma, honestamente, estude".

## O que o código diz (lido por dentro, 15/12)
1. **Crachá do robô** (`functions/stella.js passe`, porta `stellaPasse`): só nasce para quem prova a CONTA Google do PC ou da nuvem
   (`verifyIdToken` + `ondeDaConta`). Leva `robo`, `onde`, `ate`; vence e a ponte renova sozinha (`ponte_stella.cracha`).
2. **Pulseira** (`functions/sala.js entra`, porta `salaEntra`): nasce para quem sabe o CÓDIGO de 6 dígitos. O nome da sessão é
   DECLARADO por quem entra (`b.sessao`, qualquer um da lista, inclusive ARGUS). Trava: 5 códigos errados em 10 min.
   A entrada pela chave (`functions/mesa.js`) prova a sessão pela digital, mas só devolve o código: a pulseira é tirada do mesmo jeito.
3. **A geração da pulseira** (`ger`, `sala.sessoes[SESSÃO]`): entrar de novo com o mesmo nome derruba a pulseira anterior.
4. **"Um Argus só" entre PC e nuvem NÃO vem da geração**: vem da PRESENÇA no canal ao vivo, feita com o crachá do robô
   (`vigia.liga`: "a nuvem sai sozinha ao ver o PC presente… o PC espera ela apagar"; `lugar.py`). Para o Argus a geração só aparece
   no código como causa de defeito: `ponte_stella.retoma` ("entrar de novo… derrubaria ele e as mãos"), `vigia.pulsa` ("abria um 2º vigia").
5. **Entrar também senta à mesa**: `salaEntra` grava `sessoes.<SESSÃO>` (o app lista quem está por ali), liga a sala na 1ª entrada e
   dispara a faxina. Isso é do servidor, não da pulseira.
6. **A pulseira tem máquina própria**: porta guardada em arquivo (`ao_vivo.guarda_porta`), renovar de hora em hora (`_renova`),
   a mesma porta repartida com as mãos (`aparelho`), regras próprias no banco (`daSala`) e nas fotos (`daSalaS`).
7. Quem usa a pulseira: o Argus (`vigia.py`, `lugar.py`), as mãos dele, e os visitantes (`central/sala.py`: Claudinho e os olhos).

## As três saídas
- **A · Como está + leitura para o crachá do robô.** Pequena. Resolve a escuta da sala. Mantém as duas máquinas e os defeitos da geração.
- **B · Um crachá só para os ROBÔS.** O robô senta à mesa por uma porta (fica em `sessoes`, sem geração) e lê e escreve com o crachá
  de robô; a regra exige que o nome na ordem/mensagem seja o do próprio robô. Os visitantes (Claudinho, os olhos) seguem com a pulseira.
  - Ganha: quem tem só o código deixa de poder se passar pelo Argus (hoje pode); some a classe de defeitos "derrubou o próprio crachá";
    uma renovação só; a escuta serve para tudo; o Argus fica com UMA identidade (a mais forte).
  - Custa: regras do banco e das fotos (cada cláusula da sala), a porta na nuvem (uma rodada do dono), `SalaNuvem`/aparelho/`lugar.py`,
    e a mesa inteira testada de novo no celular (falar, mãos, foto, vídeo, a troca PC ↔ nuvem).
- **C · Um crachá só para todos.** Não dá: o visitante não tem conta para provar quem é; o código (a pulseira) É o crachá dele.

## Recomendação
**B.** O dono tem razão para o Argus: o segundo crachá não lhe dá nada que o primeiro não dê melhor, e já custou defeitos.
A pulseira fica para quem só tem o código. Ordem: depois da troca dos nomes dos olhos (as duas mexem nas mesmas regras e funções —
uma rodada do dono serve às duas). A saída A não se faz: B já traz a leitura.

## Correção
Em 15/12 22:33–22:37 a ESBOCO disse que a pulseira é o que garante "um Argus só" na tela do dono. Para o Argus isso está errado
(item 4): quem garante é a presença. A geração garante "um por nome" só entre visitantes.

## Emenda do dono (15/12 22:51): "os olhos também não faz sentido, eles são parte do Argus, a pulseira na verdade, só serve para você"
Conferido no código: os olhos que o Argus chama rodam NO PC, postos à mesa pelo plantão (`ponte_stella.ouvido`: escuta por eles;
cada um responde com `mesa.py diz`), e hoje entram com uma chave guardada no PC (`central/sala.py`: `ARGUS_MESA_CHAVE` → `mesaEntra`
→ o código → a pulseira com o nome do olho). Rodam na mesma máquina que tem o crachá do robô. O dono está certo.

**A saída B fica assim:** o crachá do Argus serve ao Argus E aos olhos dele (na ordem e na fala vai o nome do olho, para a tela do
dono mostrar quem é; a regra aceita os nomes dos olhos só com o crachá do Argus). A pulseira fica SÓ para a sessão de fora (Claudinho).
- A mais do que já estava: sai a chave dos olhos no PC e as digitais de cada olho na nuvem (`functions/mesa.js DIGITAIS`: fica só a
  do Claudinho); a lista de nomes que o código de 6 dígitos aceita (`sala.js SESSOES`) encolhe para o Claudinho — quem tem só o
  código não se passa mais por robô NEM por olho.
- CONFIRMADO pelo dono (15/12 22:54, "exatamente"): toda sessão de fora entra na mesa SÓ como Claudinho; nome de olho é só do que o
  Argus chama. (O cofre "Cofre da Mesa — ESBOCO" deixa de ter uso; fica o do Claudinho.)
