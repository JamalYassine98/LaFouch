# V3 · a tela de cada sessão mora no PC e é filmada (aprovado pelo dono 07/12 00:49) — parte 1: o desenho
ESBOCO (fênix) · 07/12 04:15 · por dentro (não muda tela do app; regra 6b) · nada implementado ainda.

## Hoje
`mesa.py entra` liga o aparelho da sessão AQUI, na nuvem do Claude (`liga_aparelho` → `aparelho.na_mesa(quem=<S>)`). Na nuvem não há
`casa.pc_central`, então o Transmissor (vídeo) não liga e a sessão aparece na Reunião só em FOTO. O Argus já roda no PC com vídeo.

## Proposta (o jeito natural — um lugar só: o mesmo `na_mesa` do Argus, no PC, para todos)
1. **A porta vai ao PC, não o aparelho:** `mesa.py entra` deixa de abrir o navegador aqui. Grava a porta da sessão (o mesmo
   `~/.mesa/<S>.json`, com o `renova`) em `D:\Stella\central\sala\aparelhos\<S>.json` (só no PC do dono; nunca no projeto/nuvem).
   Sai `liga_aparelho` + `aparelho` do mesa.py (substituídos no mesmo passo, regra 12d).
2. **A ponte do PC abre o aparelho:** a cada volta, para cada `aparelhos/<S>.json` novo → `aparelho.na_mesa(S, log, para, quem=<S>)`
   com o Transmissor (vídeo + olho `sala/olho/<s>`). Um por sessão (`_ATIVOS` já garante). A mesa acabou → apaga o arquivo e fecha.
3. **Comandos da sessão:** `aparelhos/<S>.pedido.json` ({faz: abre/toca/foto…}) → a mesma fila `pedidos` do Argus (`faz(A, o)`);
   resposta em `<S>.resposta.json`.
4. **Trava (Argus):** prova `prova_v3_sessoes.py` — dois aparelhos de mentira: a porta escrita vira aparelho com vídeo; mesa fechada
   → aparelho sai; um só por sessão.
5. **Ordem:** ESBOCO primeiro, prova no celular do dono (a câmera da ESBOCO em vídeo na Reunião); depois APP, NUVEM, SITE.

## Falta para começar
- A sessão precisa ESCREVER no PC: acesso à pasta `D:\Stella` nesta conversa (pedido negado pela trava do app — o dono aprova aqui,
  no app). Sem isso a porta não chega ao PC.
- Mudar o laço da ponte pede o PC religar a Stella (regra do FENIX).
