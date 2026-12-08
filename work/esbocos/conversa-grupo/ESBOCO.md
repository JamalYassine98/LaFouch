# CONVERSA DE GRUPO na mesa (APROVADO pelo dono 07/12 04:16: "Aprovado, chame a app também para trabalharem nisso")
Pedido (04:14–04:16): "tecnicamente eu não deveria precisar falar seu nome cada vez — é tipo uma conversa de grupo do WhatsApp" ·
"quando você responde uma mensagem específica do WhatsApp ao arrastar o swipe da mensagem? Quero isso também".

## Parte A — a regra de quem responde (ESBOCO · tools/mesa.py · por dentro)
Um lugar só (`e_comigo`), nesta ordem:
1. a mensagem RESPONDE a outra (campo `responde: {sessao, em}`) → só a sessão daquela mensagem;
2. a frase abre com nome(s) ou "todos" → esses (como hoje);
3. sem nada → **a última sessão que o dono chamou pelo nome** (ou respondeu arrastando) — o fio da conversa; "todos" desfaz o fio
   (sem nome depois de "todos" → a última voz, como hoje).
Sai a regra antiga "a última voz da mesa" como padrão (era o erro: APP/PC falando no meio roubavam a conversa).
Trava: `work/stella/provas/prova_conversa_grupo.py`.

## Parte B — arrastar para responder (APP · src/nucleo/conversa.js + CSS da conversa) — esboço montável a seguir
- Arrastar um balão de SESSÃO para a direita (≥ 56 px, só horizontal; a lista continua rolando na vertical) → vibra leve, aparece em
  cima da caixa a faixa da citação: barra de 3 px na cor da sessão + nome da sessão + 1ª linha da mensagem (uma linha, "…") + ×
  para desfazer (o × é o "desfazer" da citação, não fechar janela).
- Enviar → a mensagem do dono leva `responde: {sessao, em}`; no balão do dono aparece a mesma citação pequena em cima do texto;
  tocar na citação rola até a mensagem citada.
- Balões do dono não arrastam (não se responde a si mesmo). Movimento: a curva e o tempo únicos do app (regra 17).
- NUVEM: conferir se as regras da sala aceitam o campo `responde` nas mensagens do dono (só {sessao ∈ SESSOES, em ≤ 40}).

## Esboço montável da parte B (ESBOCO 07/12 04:3x) — base app/atualiza-ao-vivo 0236a38f9 (v667)
`mudanca.patch` (conversa.js · teste-ao-vivo.js · style.css) · `esboco_responder.jpg` (HOJE · arrastando · respondendo · enviada) · `fotos.py`.
Como fazer (jeito natural, um lugar só): o gesto e a citação moram no componente único da conversa (cvCria, opção `responde`), então
toda conversa que ligar a opção ganha o mesmo jeito; a Reunião liga. A faixa da citação fica em cima da caixa e a lista abre o lugar dela
(`.cvCitando`), nunca cobre a última mensagem. Movimento: `.25s var(--ease)` (a curva única). Fora: os balões nas câmeras (o reuFala) não arrastam nesta parte.

## Para o futuro (dono 08/12 18:4x — "fica para o futuro", não é aprovação)
- A regra de "para quem é" vai crescer até uma interação INTELIGENTE, como num grupo de WhatsApp (o ajuste de hoje, c97c5fff0 — a conversa volta depois de uma pergunta de lado —, é só um passo).
- Responder arrastando (swipe) uma mensagem = só aquela sessão responde (já existe na parte B, `responde`); o dono vai detalhar mais.
