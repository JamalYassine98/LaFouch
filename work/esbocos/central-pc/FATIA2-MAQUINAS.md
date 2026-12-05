# Central Stella · FATIA 2 — Máquinas com dados (ESBOCO 03/12/2026; atualizado 05/12 com o sinal de vida honesto e o Religar)

Pedido do dono (03/12 10:32): começar a fatia 2. A tela já está aprovada (esboco_central_stella.jpg, parte Máquinas com os retratos e a
bolinha) e o montável da fatia 1 já tem o lugar (tela vazia). Falta o DADO: o plantão do PC contar o que faz.
Encaixa no desenho da central da Stella aprovado em 02/12 12:49 (work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md): mesma porta `stellaPasse`,
mesma presença, sem chave guardada no projeto (regra 22), só o grátis (regra 23).

## 1. Quem escreve (dono 03/12 10:35: "pense no meu PC como um potenciador — eles ficam mais fortes")
Cada robô também MORA no PC quando estuda lá: o PC é o potenciador dele. Então cada um tem o próprio crachá do PC pela mesma porta
`stellaPasse`: `robo: semp, onde: pc`, `robo: titan, onde: pc`… e `robo: argus, onde: pc`. O plantão é a casa onde eles moram no PC:
ele pede à porta o crachá de quem vai estudar e escreve com ele. Assim o estudo do Semp é escrito PELO Semp do PC, e as regras deixam
cada um escrever só o que é dele. O mesmo robô na nuvem tem `onde: nuvem`: é o mesmo robô, a mesma régua, só muda onde rodou.
Os crachás nascem do login do Google que fica no PC (fora do projeto, regra 22) e vencem sozinhos.

## 2. Onde e o quê (um documento por máquina, sempre substituído — nada cresce)
`stellaMaquinas/{onde}` (onde = `pc` | `nuvem`; regra no ar no TESTE desde 03/12, ramo da NUVEM):
- `vivo` (hora do servidor) · `por` (o robô do crachá) · `fazendo` {robo, o_que ≤ 80, desde} ou nulo · `pausado` (sim/não)
- `saude` — o SINAL DE VIDA HONESTO (dono 05/12, passo 5; o juízo é o de work/stella/central/saude.py, um lugar só):
  {situacao: esperando | trabalhando | travado | parado, etapa, online (sim/não), atualizado (sim/não), commit (curto), motivo}
  (≤ 8 chaves, como a regra pede; a placa, o disco, os ouvidos e as vozes entram quando cada um ganhar o fio)
- A bolinha da Máquina e o raio do escudinho saem do MESMO juízo: verde esperando · amarelo trabalhando, sem internet ou pausado ·
  vermelho travado ou parado (o app também diz "parado" quando o `vivo` passa de 15 min sem mudar: o PC sumiu)
- `limite_gratis` {usado_pct} (só na nuvem)

`stella/estudos/{auto}` — o resultado de cada estudo:
- {robo, o_que ≤ 80, onde pc|nuvem, estado pronto|parou|sem_selo, resumo ≤ 120, comeco, fim, expira (+30 dias, o prazo do Firestore apaga)}
- Nada de cliente, venda com nome, número de cartão ou dado de saúde: só o nome do estudo e o resultado geral.

O "Agora" (registro ao vivo, linha por linha) NÃO vai para a nuvem: fica no PC (é muito texto). Na Central aparece só o `fazendo`.

## 3. Quanto escreve (cabe folgado no grátis: 20 mil escritas/dia)
- `stellaMaquinas/pc`: quando o estado muda + um sinal de vida a cada 2 min (720/dia), porque o app do teste diz "PC ligado" com o `vivo` de até 3 min (src/familias/voz.js, v650).
- `estudos`: uma escrita por estudo terminado (dezenas por dia).

## 4. Quem lê
Só o dono (o app com o login dele). As regras: criar/mudar `maquinas/{onde}` só o robô com `onde` igual ao do login; `estudos` só cria,
ninguém muda nem apaga pelo aparelho.

## 5. Pedidos de longe (Pausar, Retomar, Religar, Conferir as vozes, Saúde)
Já existe a peça certa no desenho aprovado: `stellaPedidos` (para: argus, acao da lista fechada: `pausar`, `retomar`, `religar`
(dono 05/12 09:28: religa de longe pelo app — falta a NUVEM pôr na lista), `conferir_vozes`, `saude`). A ponte do plantão põe o
`religar` na caixa como `pedidos/religar-*.json` — o mesmo pedido do menu do escudinho, atendido pelo escudinho (saude.escudinho_decide). O plantão lê os pedidos dele, faz e responde em `estado`/`resposta`. Nenhum desses mexe na loja: não pede a digital.

## 6. Quem faz o quê
- **NUVEM:** as regras e a `stellaPasse` (um crachá por robô com `onde: pc`) (já no plano da central da Stella, agora liberada), o prazo de 30 dias dos estudos.
- **ESBOCO (Argus/plantão):** o plantão escreve `maquinas/pc` e `estudos`, e lê os pedidos — em work/stella/robos/argus, testado no emulador do Firebase
  antes de ligar na nuvem de verdade.
- **APP:** a parte Máquinas lê `maquinas/*` e `estudos` (retratos com a bolinha, painel do robô, últimos estudos com PC/Nuvem).

## 7. Decidido
Dono 03/12 10:35: cada robô tem o próprio crachá do PC (o PC é o potenciador deles). Nada novo de tela.
