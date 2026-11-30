# Teste ao vivo no celular — conceito (ideia do dono 30/11/2026 17:16–17:25; elaborado pela SITE com a permissão dele, "Elabore")
Não é aprovado: é o pedido de esboço para a ESBOCO desenhar (regra 5). Nada implementado.

## O que o dono quer
"O mesmo poder que vocês têm ao abrir um navegador no PC, mas no meu CELULAR", AO VIVO: as sessões testando tudo enquanto ele
assiste e mexe junto; mais tarde o robô dele (quando tiver motor) vê e interage na mesma hora que as sessões. Ganho: TEMPO.

## Como (proposta da SITE, no jeito natural — regra 12)
1. Só no LaFouch Teste (canal de teste; o oficial nunca tem): botão "Testar com o Claude" mostra um código de 6 números, vale 1 h.
2. O dono manda o código na conversa; a sessão entra numa SALA da nuvem de testes (lafouch-teste) com esse código.
3. A sessão manda um ROTEIRO (20–30 passos: toca, rola, digita, confere); o app executa na hora, no aparelho real, com o MESMO
   código do Argus que já roda no Android emulado (motor/js: base.js, dedo, retrato) — um lugar só, nada copiado.
4. O Argus dentro do app compara cada tela com o Projeto por código; volta para a sessão só o resumo e a foto do que deu
   diferente ou erro (regra 18: "o programa mede, a IA olha só suspeitos"). Passo a passo com foto só quando o dono pedir.
5. O robô do dono entra na mesma sala depois (o que um vê e faz, o outro vê).

## Conferido pela SITE (30/11 17:22)
- A sessão alcança direto o Firebase (firestore.googleapis.com, cloudfunctions.net) — não depende do GitHub.

## Segurança e custo
- Só dados de teste; sem senha nem chave guardada: o código de 6 números é a chave e vence sozinho (regra 22).
- Nuvem: algumas milhares de leituras por hora (dentro do grátis). Token: estimativa ~ igual ou menor que os testes de hoje
  (10–30 leituras da sessão por rodada de 30 min), medir na 1ª rodada.

## Limites
- Só dentro do app e do site; avisos do Android (permissão da câmera), outros apps e configurações ficam de fora.
- O toque é pelo código (não um dedo de verdade); a sessão trabalha enquanto está conversando com o dono.

## Quem faz (depois do esboço aprovado)
- ESBOCO: Argus dentro do app (a coleta do Android emulado vira a coleta do aparelho real) + o esboço do botão e da tela do código.
- APP: botão e sala só no LaFouch Teste (src/nucleo, junto do canal e do relatório).
- NUVEM: sala/<código>/ (ordens e respostas), regras e prazo de 1 h no lafouch-teste.
- Ordem: depois que o LaFouch Teste estiver instalado (Fases 2+3).
