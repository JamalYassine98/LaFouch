# A Reunião (só no LaFouch Teste) — ESBOCO 05/12/2026 17:2x · parte 1 de 3 · esperando o dono
Substitui o esboço "Esboços no celular" (v3 aprovado 02/12 15:17): o mesmo quadrado virou a NOSSA MESA DE REUNIÃO (dono 05/12 15:44–15:48).
Esboço: `esboco.jpg` (5 quadros). Mudança: `mudanca.patch` sobre `base.txt` (= v654, origin/app/atualiza-ao-vivo). Fotos: `fotos.py`.
As câmeras do esboço são fotos de verdade do v654 (`img/`), cada uma com a tela que a sessão teria aberta.

## O que entra (só quando CANAL.nome === 'teste'; o oficial não muda nada)
- Início: o quadrado **Reunião** (família dos lugares), com "N na mesa" (verde) · "N para aprovar" (amarelo) · "mesa fechada".
- Tela `reuniao` "Reunião": no topo "4 na mesa · até 17:40" (a hora em que a sala vence); a GRADE das câmeras (2 por linha) — cada câmera
  é o MESMO monitor dos olhos do Argus (.saMon), com a etiqueta "● APP · Clientes"; embaixo "Esboços na mesa" (a lista aprovada, ›);
  e a CAIXA DE CONVERSA ÚNICA "Fale com a mesa", sempre à vista em cima do chão (--chao, esboço 38).
- Tocar numa câmera → tela `reucam` (lugar ›, "‹ Reunião"): a tela da pessoa grande (o mesmo quadro da câmera ampliada do Argus),
  o que ela faz ("implementando · Clientes") e "Fale com APP".
- Mesa fechada (sem sala aberta): a tela vazia da família — "Abra o código em Ajustes › Ligar laboratório…".
- Abrir um esboço e decidir: IGUAL ao aprovado v3 (faixa amarela "ESBOÇO · nome" + "Decidir ⌃" → Aprovar / Pedir ajuste).

## Lógica (um lugar só, nada de remendo)
- Quem está na mesa = a SALA do teste ao vivo (o código do dono, 1 h): cada sessão que entrou pela porta salaEntra é uma cadeira; o
  Argus tem cadeira fixa. A câmera = a última foto que o aparelho dela mandou para a sala (salas/<c>/fotos, regra já no ar).
- A caixa de conversa passa a ser UMA classe só (.tvCx/.tvEnv, sem o #tvConversa na frente): a sala do teste ao vivo e a Reunião usam a mesma.
- Arquivo novo `src/97-reuniao-teste.js` (substitui o `97-esbocos-teste.js` do v3, que não chegou a ser implementado); vai para
  `src/familias/laboratorio/` quando o passo 0 for aprovado.

## Partes seguintes (depois do OK)
2. As câmeras de verdade: o aparelho de cada sessão manda a foto para a sala (só enquanto o dono olha; peça NUVEM + APP).
3. A conversa da mesa: salas/<c>/mensagens (regra já no ar) — "Fale com a mesa" e "Fale com APP".
E a peça da mesa compartilhada (work/esbocos/mesa-compartilhada): o crachá da sala para as sessões entrarem na sincronização.

## Testado (simulador, celular do dono, escuro, letra 1×)
Hoje × Proposta montados do v654; 5 telas sem erro de página. NÃO testado: aparelho real, câmeras de verdade, conversa de verdade.
