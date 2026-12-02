# Esboços no celular (só no LaFouch Teste): ESBOCO 02/12 14:56–15:1x, ideia do dono 14:54 ("vamos fazer agora"). Esperando o dono.
Esboço: `esboco.jpg`, com 6 quadros. Mudança: `mudanca.patch` (base `base.txt` = v642 8a8d097 + o app só escuro aprovado). Fotos: `fotos.py`.
As fotos abrem o app em `http://lafouch-teste:<porta>/`, para o canal dizer "teste", como a casca do APK de teste.

## O que entra (só quando CANAL.nome === 'teste'; o oficial não muda nada)
- **Ajustes › Este aparelho:** a linha "Esboços para aprovar · N ›" (lugar, `vai: 'esbocos'`).
- **Tela `esbocos`:** "Esboços para aprovar". A lista vem de `CANAL.atualiza + 'esbocos/lista.json'`, publicado pelo GitHub com os esboços "esperando o dono" da Fila. Lista vazia = a tela vazia da família.
- **Tocar num esboço:** o Teste vai para `CANAL.atualiza + 'esbocos/<id>/'`, a cópia montável do esboço publicada pelo GitHub, com a nuvem de testes.
  - Lá o app acha `esboco.json` e entra no MODO ESBOÇO: a faixa do canal vira "ESBOÇO · <nome>" em amarelo.
  - A barra fina `.lfPe` acima da barra de baixo traz três botões:
    - **Aprovar:** faz na hora, com "Desfazer" no aviso curto (regra S418: volta fácil);
    - **Pedir ajuste:** janela de baixo com o texto e "Enviar";
    - **Sair:** volta ao Teste normal.
- **Chão do aviso curto:** `chaoMede` passa a contar as barras `.lfPe`. É um lugar só: o aviso nunca fica atrás da barra.

## Falta ligar (NUVEM + ESBOCO), depois da aprovação
- `esbGrava` hoje só guarda no aparelho. Na versão real, grava em `esbocos/<id>` na nuvem de TESTES (central da Stella), e a sessão do esboço lê de lá.
- Um workflow publica cada esboço montável (`esboco.prepara`) em `teste/esbocos/<id>/`, com `esboco.json`, e mantém a `lista.json`. Sai pelo atalho sem chave.
- O arquivo novo `src/97-esbocos-teste.js` vai para a pasta da família (`src/familias/esbocos/`) quando a família ganhar a pasta (a modularização).
