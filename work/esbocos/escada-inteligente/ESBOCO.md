# A ESCADA INTELIGENTE (ESBOCO · 08/12/2026 · o dono: "você tem que ver a rota de maior eficiência" → FEITA por dentro 08/12, falta o PC) — parte do cérebro (work/esbocos/cerebro-final), por dentro (6b)
Pedido do dono (08/12): "não é que os 3 cérebros são usados ao mesmo tempo. Ele decide exatamente o que precisa" · "quanto mais ele
precisa subir o nível, ele aproveita os níveis anteriores também como suporte, assim economizando tokens" · "o Claude mesmo precisa ter
essa inteligência interna, alternar entre Haiku, Sonnet e Opus, de forma inteligente, usando Groq e PC como suporte, de forma autônoma
e super eficiente". Fica a regra do trio (caiu o Groq → PC + Claude; caiu o PC → Groq + Claude; sem créditos → os de baixo sozinhos).

## Hoje (medido 08/12, cerebro/escada.py + motor/pede_stella.py)
- Cada pergunta da conversa tem ~8.000–8.900 letras (~2.500 pedaços). Toda pergunta começa no Groq + PC, mesmo a pesada.
- Discordaram → Haiku com a pergunta INTEIRA; Haiku sem certeza → Sonnet com a pergunta inteira DE NOVO, sem saber o que o Haiku disse;
  depois o Opus, de novo do zero. Até 3 × 2.500 pedaços pagos, e cada um recomeça.
- A consulta (B3) passa pela escada inteira: se o Groq e o PC discordam só sobre QUAL consulta pedir, o Claude é pago só para pedir a
  consulta — e pago de novo para responder. Até 3 rodadas pagas numa mensagem.

## A proposta — 4 peças, um lugar só (escada.py), a mesma para os 6 robôs
### 1 · A TRIAGEM (grátis, antes de pensar): quem precisa entrar
O código (sem modelo, ~0 s) dá à pergunta um PESO e o tipo provável, pelas palavras e pelo que vem junto (foto, conta, "por que",
código, "programa", vários passos) e pelo placar do tipo:
| Peso | Exemplo | Quem entra | O Claude, se precisar, começa no |
|---|---|---|---|
| simples | "falta muito?", "bom dia", andamento | Groq + PC (concordaram = vale, R$ 0) | Haiku |
| normal | "o que faz o botão +?", uma regra da loja | Groq + PC; discordam → Claude | Haiku |
| pesado | "por que o Salvar some?", conta com etapas, causa de defeito | Groq + PC fazem o SUPORTE (abaixo); o Claude decide | Sonnet |
| muito pesado | programação, lógica pesada (dono: "o Opus faz a programação e a lógica pesada") | o suporte + o Claude | Opus |
A triagem APRENDE como o roteador de hoje: o placar passa a ser por tipo E por degrau — o tipo em que o Haiku é corrigido pelo Sonnet
em ≥ 20% (10+ vezes) começa no Sonnet; o tipo em que o Sonnet nunca precisou do Opus fica no Sonnet. Errou para baixo = sobe; para cima
= desce na próxima. Sem créditos do mês, todo peso fica no Groq + PC (a regra de hoje).

### 2 · OS DE BAIXO COMO SUPORTE (o que economiza)
Antes de subir, o Groq e o PC fazem o trabalho barato: (a) as CONSULTAS — quem pede e quem lê o resultado é sempre o de baixo; o Claude
recebe os fatos já achados e nunca é pago só para pedir uma consulta (se ainda faltar algo, ele pode pedir UMA, que conta no máximo de 2);
(b) o RASCUNHO de cada um. O que sobe é um PACOTE CURTO, não a pergunta inteira: a ficha do robô + a pergunta + a conversa recente + os
FATOS achados (com a fonte) + os rascunhos resumidos (resposta, certeza, tipo — não o JSON inteiro). Meta: ≤ 1.200 pedaços (hoje 2.500+).
O que é fixo (as regras e a ficha) vai em primeiro lugar e marcado para o "cache" do Claude: a 2ª pergunta em 5 min paga ~10% dessa parte.

### 3 · SUBIR SEM RECOMEÇAR (Haiku → Sonnet → Opus)
Quem sobe recebe o pacote + o que o degrau de baixo respondeu ("o Haiku disse X, certeza Y — confira"). O de cima CONFERE e corrige; não
pensa de novo do zero, e a resposta dele é curta (≤ 600 pedaços para conferir; os 1.500 só para escrever do zero). Para no primeiro que tem
certeza. Discordou do de baixo = o placar da peça 1 anota (é assim que a triagem aprende).

### 4 · A CONTA DE CADA PERGUNTA (o dono vê)
Cada resposta guarda o caminho e o custo: quem entrou, quantos pedaços, US$ (já existe o _anota_gasto; passa a somar por pergunta). O
placar mostra a média por peso — é a prova de que ficou mais barato sem ficar mais burro.

## O que NÃO muda
Nenhuma tela; a reserva nunca na conversa; o Claude só com os créditos do mês; a auditoria por amostra (10%) continua; o trio continua.
(As sessões do PC — os olhos, `claude -p` — usam a mesma triagem para escolher o modelo quando a sessão potenciada nascer; anoto lá.)

## A PROVA (escrita antes)
1. prova_escada_inteligente (falsos, sem gastar): simples + par concorda → o Claude não entra · pesado → começa no Sonnet · muito pesado
   → Opus · a consulta é pedida e lida no Groq/PC, nunca paga · o Sonnet recebe o rascunho do Haiku · o pacote ≤ 1.200 pedaços · caiu o
   Groq → PC + Claude; caiu o PC → Groq + Claude; sem créditos → os de baixo · a triagem sobe o tipo corrigido 20% e desce o que sobrou.
2. A prova de raciocínio no PC (os 18 casos), com e sem o Claude: a nota NÃO cai e os pedaços pagos por pergunta CAEM (antes × depois na
   mesma rodada; meta: metade).
3. As provas de hoje não caem (prova_cerebro, prova_soma_sem_claude, prova_ferramentas, prova_cotas, prova_plantao).

## Custo
Menos que hoje: o grátis faz mais; o Claude recebe menos e para mais cedo. Nenhum gasto novo.

## FEITO 08/12 (cerebro/escada.py: peso, rota, sobe, _resumo; prova_escada_inteligente 15/15; as provas de antes sem queda; --falso 18/18)
A ROTA DE MENOR GASTO (dono 08/12: "os tokens já são calculados antes — rotas de maior eficiência, o menor gasto para os mesmos
resultados"): antes de pagar, conta os pedaços da pergunta e calcula o gasto esperado de cada começo, C(i) = preço(i) + (1 − chance de
o degrau i resolver) × C(i+1); começa no de menor gasto entre os que têm chance ≥ 50%. A chance vem do peso e é corrigida pela experiência
do tipo (as subidas gravadas no cérebro). Na conta, o Haiku é tão barato que vale tentá-lo primeiro até no pesado; na programação e na
lógica pesada o Haiku e o Sonnet ficam abaixo do piso e vai direto ao Opus. A tabela fixa dos pesos (acima) virou só o palpite inicial.
Falta: a prova de raciocínio no PC (nota não cai; os pedaços pagos por pergunta caem) — a conta vem em cada resposta ('gasto').

## O dono decidiu (08/12): "não sou eu quem decide, você tem que ver a rota de maior eficiência"
1. A tabela dos pesos (o Opus só para programação e lógica pesada — certo?). 2. Os de baixo fazem as consultas e o rascunho; o Claude só
decide. 3. Começo pela peça 2 + 3 (a economia maior) e depois a triagem que aprende?
