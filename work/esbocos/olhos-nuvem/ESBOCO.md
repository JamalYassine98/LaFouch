# OS OLHOS NA NUVEM — o PC é o potenciador (dono 09/12 ~05:05: "Sim! É a mesma lógica: tudo na nuvem e o PC é o potenciador; o limite
# de uso está em 99%, você precisa poder usar os créditos de uso também") — esboço da ESBOCO, esperando o dono
Base: as sessões potenciadas (APROVADO 08/12, work/esbocos/sessoes-potenciadas): o olho–PC = `claude -p` no PC, pelo plano e, com o
plano cheio, pelos CRÉDITOS (trabalho.py: plano → créditos, teto do dia até 11/12). O que falta: com o PC DESLIGADO (a luz caiu 09/12)
nenhum olho trabalha — os pedidos (status.py pede-pc, o "APP, …" e o recado do chat) esperam na fila.

## A proposta (uma regra só, a mesma de hoje)
O pedido ao olho é o MESMO arquivo de hoje (docs/status/pc/<id>.json no main). Quem o executa:
1. **PC ligado** (a batida dele em stellaMaquinas/pc com menos de 5 min) → o PC, como hoje (o potenciador: rápido, placa, Android).
2. **PC desligado** → o OLHO NA NUVEM: o mesmo trabalho.py, numa máquina da nuvem, pelos CRÉDITOS da API (o plano não existe lá) — o
   mesmo ramo pc/<papel>/<id>, o mesmo resumo, a mesma volta ao chat. Quando o PC volta, ele retoma a fila (nunca os dois no mesmo pedido).

## Onde roda a máquina da nuvem — duas opções
| | A · GitHub Actions (recomendada para JÁ) | B · Cloud Run na casa lafouch-stella |
|---|---|---|
| Como | um robô `olho-nuvem.yml` acorda a cada pedido novo em docs/status/pc/ e vê se o PC está vivo; se não, roda o pedido | um trabalho (job) na casa da Stella, acordado pela mesma condição |
| Máquina | 4 CPU, 16 GB, Chromium já pronto, até 6 h por pedido | do tamanho que pedirmos (ex.: 2 CPU, 4 GB) |
| Custo | **zero** enquanto o repositório for público; privado = 2.000 min grátis/mês (o plano Free do GitHub) | ~US$ 0,16 por hora de trabalho (2 CPU, 4 GB) e parte grátis por mês — **valores a conferir** na página de preços do Google antes de ligar |
| Fazer | 1 robô + a chave da API como segredo do GitHub | o contêiner, o job, o gatilho e a chave no cofre da casa |
| Pronto em | um pedido à NUVEM/PC | vários passos |
Os CRÉDITOS da API são os do mês (claude_mes_usd, o teto do dia do trabalho.py vale igual); a reserva comprada nunca.

## O que o dono faz (regra 22: chave só em segredo; regra 23: nada gasta sem ele)
- Escolher A ou B.
- A: pôr a chave da API (a mesma dos créditos) como segredo do repositório, com o nome ANTHROPIC_API_KEY — no GitHub, Settings ›
  Secrets and variables › Actions. Nenhuma sessão vê nem escreve a chave.

## O que muda para o senhor
- PC desligado: "APP, …" / o recado do Argus / o pede-pc das sessões continuam andando (mais devagar para começar: ~1–2 min).
- Os OLHOS na câmera do escritório dizem "na nuvem" em vez de "no PC" (o mesmo estado; texto já aprovado no cartão do olho).
- Esta conversa (a ESBOCO aqui) continua pelo plano: com o plano em 100%, o senhor fala com as sessões pelo CHAT do app ("Esboço, …"),
  e quem trabalha é o olho na nuvem, pelos créditos.

## DECIDIDO (dono 09/12): "Sim use o github actions" — opção A. FEITO (ESBOCO): .github/workflows/olho-nuvem.yml + work/stella/central/olho_nuvem.py (o mesmo trabalho.py; onde="nuvem" no resultado; o PC não toca no pedido da nuvem; teto do dia OLHO_NUVEM_TETO_USD, padrão US$ 10, somado dos resultados de hoje nos ramos). prova_olho_nuvem 11/11, prova_trabalho 41/41. AJUSTE (dono 09/12: "eu criei uma chave versão nuvem"): a chave NÃO vai ao GitHub — o robô a LÊ do cofre da casa (lafouch-stella) por uma ponte só dele. FALTA (dono, uma vez no Cloud Shell do lafouch-stella): bash tools/configura-olho-nuvem.sh (mostra as chaves) e bash tools/configura-olho-nuvem.sh <nome>.
