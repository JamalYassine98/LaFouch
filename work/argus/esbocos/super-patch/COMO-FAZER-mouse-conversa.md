# Super patch · parte 1: o MOUSE do Claude + FALE COM O CLAUDE (ESBOCO 04/12 00:2x; dono 04/12 00:07–00:08)
Base: app/atualiza-ao-vivo 02612ec89 (v648). Montável: mudanca-mouse-conversa.patch (src/nucleo/teste-ao-vivo.js + www/style.css).
Esboço: esboco_mouse_e_conversa.jpg (escuro, 407 px). Só no LaFouch Teste, só com a sala do Teste ao vivo ligada.

1. MOUSE (só app): `toca` → o círculo (28 px, cor de ação, etiqueta "Claude"; a etiqueta vai para a esquerda perto da borda) desliza
   até o centro do botão (.46 s, a curva --lux-in), faz a onda e SÓ ENTÃO clica; `rola` → arrasto no meio da tela e rolagem suave.
   "reduzir movimento": sem deslizar nem onda. Some quando a sala termina (tvMuda).
2. FALE COM O CLAUDE: com a sala ligada, a caixa de conversa (campo "Fale com o Claude" + enviar redondo, 44 px) fica sobre a barra
   de baixo (--chao), com os 3 últimos balões acima (dono à direita, Claude à esquerda) e um degradê do fundo para ler sobre a tela.
   Envio → POST salas/{código}/mensagens {de:'dono', texto ≤500, em ISO}; a cada ronda (2 s) o app lê as de:'claude' novas.
   NUVEM (regras do lafouch-teste): salas/{c}/mensagens — criar: o aparelho dono da sala (de:'dono') OU o login da sessão que entrou
   pelo salaEntra (de:'claude'); ler: os dois; texto string ≤ 500; em string; sem update/delete; só com a sala ligada.
   Sessão: work/argus/setor_app/ao_vivo.py ganha `fala(texto)` e `ouve()` (mesmo login curto da sala).
Testado no simulador: toque de verdade pelo condutor (TV_FAZ.toca) com o mouse; balões e caixa; nenhum erro de página.
Não testado: celular real, a regra da NUVEM (ainda não existe), a leitura das mensagens pela nuvem.

# Parte 2 · VOZ DOS ROBÔS na Central Stella › Máquinas (dono 04/12 00:12: "quero a parte 2 junto com a parte 1")
Montável: o MESMO mudanca.patch (as duas partes juntas; família nova src/familias/voz.js + bloco "VOZ DOS ROBÔS" no style.css; a tela
v-voz no index.html e na lista de telas; a Voz é espaço da Stella como a Central — o mesmo fundo, sem topo e sem barra).
Esboço: esboco_voz_central.jpg (Central › Máquinas com a linha "Voz dos robôs ›" · a tela Voz com resultado e "Robótica").
- Voz (lugar, "‹ CENTRAL STELLA"): PC ligado/desligado (bolinha) · GERAR: a frase + "Gerar" (barra andando: "o PC está gravando 8
  tomadas; a régua escolhe a melhor") · RESULTADO: ▶ ouvir, naturalidade e semelhança, "A régua diz: perfeita | N pontos" + a lista ·
  ENSINAR: "Como ficou para o senhor?" Boa | Robótica (dois lados) · se Robótica: as palavras da frase para tocar + "O que o senhor
  ouviu" · "Ensinar".
- O motor é o PC: os pedidos vão pela CAIXA NA NUVEM de testes (aprovada 02/12 00:59, ainda não feita): caixa/{id} {setor:'voz',
  gera:{frase, robo} | ensina:{caixa, fala, palavras[], motivo}} → o plantão pega, faz (Qwen clonando verdade/vozes/argus.wav, 8
  tomadas, a régua escolhe; ensina = regua/aprende.py) e escreve o resultado {audio (Storage), natural, semelhanca, problemas[],
  palavras[]} no mesmo documento. Sem a caixa, o app avisa "use o VOZ.bat no PC" (o pedido não se perde).
  NUVEM: caixa/ nas regras do lafouch-teste (só o dono cria; só o plantão escreve o resultado). PLANTÃO (work/argus/plantao): ler a caixa.
Testado no simulador: as duas telas no escuro, sem erro de página. Não testado: celular real, a caixa na nuvem (não existe ainda).
