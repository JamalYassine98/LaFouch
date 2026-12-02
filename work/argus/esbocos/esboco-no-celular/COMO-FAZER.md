# Esboços no celular (só no LaFouch Teste): ESBOCO 02/12 14:56–15:1x, ideia do dono 14:54 ("vamos fazer agora"). Esperando o dono.
Esboço: `esboco.jpg`, com 6 quadros. Mudança: `mudanca.patch` (base `base.txt` = v642 8a8d097 + o app só escuro aprovado). Fotos: `fotos.py`.
As fotos abrem o app em `http://lafouch-teste:<porta>/`, para o canal dizer "teste", como a casca do APK de teste.

## O que entra (só quando CANAL.nome === 'teste'; o oficial não muda nada)
- Início: o QUADRADO "Esboços" (a família dos lugares: Clientes, Atacado…), com "N para aprovar" ou "nenhum esperando"; no fim da grade
  (no celular do dono, com 5 quadrados, ele fecha a grade 3 × 2; com 6, abre a 3ª fileira). Sai dos Ajustes (uma porta só).
- Tela `esbocos` "Esboços para aprovar": a lista de `CANAL.atualiza + 'esbocos/lista.json'`; vazia = a tela vazia da família.
- Tocar num esboço → o Teste vai para `CANAL.atualiza + 'esbocos/<id>/'` (a cópia montável publicada pelo GitHub, nuvem de testes); lá o
  app acha `esboco.json` → MODO ESBOÇO: a faixa do canal vira "ESBOÇO · <nome>" em amarelo com "Decidir ⌃" (toque de 44 px), que abre a
  JANELA DE BAIXO da decisão (regra 16: tarefa): Aprovar (principal) · Pedir ajuste (etapa na mesma janela com "‹ Decidir", texto e
  Enviar). SAIR = o voltar do aparelho na 1ª tela do esboço volta à lista dos esboços (99c `nvVoltarAndroid`, um lugar só), como sair de qualquer lugar. Aprovar faz na hora + "Desfazer" no aviso curto (S418: volta fácil). Fecha arrastando/tocando fora.

## Falta ligar (NUVEM + ESBOCO), depois da aprovação
- `esbGrava` hoje só guarda no aparelho. Na versão real, grava em `esbocos/<id>` na nuvem de TESTES (central da Stella), e a sessão do esboço lê de lá.
- Um workflow publica cada esboço montável (`esboco.prepara`) em `teste/esbocos/<id>/`, com `esboco.json`, e mantém a `lista.json`. Sai pelo atalho sem chave.
- O arquivo novo `src/97-esbocos-teste.js` vai para a pasta da família (`src/familias/esbocos/`) quando a família ganhar a pasta (a modularização).

## Conserto do "12" do sino (02/12 15:2x)
Remontado com o conserto aprovado (work/argus/esbocos/notif-lida-ao-abrir): o "lido" ao abrir a tela (AO_ABRIR/AO_SAIR no 40-formatos-venda; Câmbio junto). Sem erro nas fotos.
