# A TRAVA DAS COTAS — esboço ESBOCO 06/12/2026 · APROVADO PELO DONO 06/12 00:12
Vem da escada oficial (aprovada 05/12 23:43): "toda cota avisa em 80% e fecha o degrau em 100%". Por dentro: nenhuma tela nova.

## O problema de hoje
- Só o crédito do Claude é contado (cerebro/escada.py, gasto.json) e o livro mora em CADA máquina: com o Argus também na nuvem (B8),
  PC e nuvem contariam separados e os 80% nunca chegariam certos.
- Groq, Cloud Run, Cloud Build, Test Lab e o depósito de imagens não são contados: o primeiro sinal seria a recusa (ou a conta do Google).

## A proposta: UM livro, UMA régua, no lugar onde se gasta
1. **Um livro só, na nuvem de testes** (Firestore lafouch-teste `stella/cotas/<AAAA-MM>` e `<AAAA-MM-DD>`): quem gasta soma ali com
   "incremento" (duas máquinas somando ao mesmo tempo não se atropelam). SEM CÓPIA no PC (dono 06/12 00:11: "um único caderno, assim NUNCA erra; dois cadernos têm margem de erro grande"): sem internet
   não há o que gastar (Claude, Groq, Google e Test Lab estão todos na internet), então a cópia não serve para nada — o gasto.json sai.
2. **Uma tabela só** (cerebro/cotas.py — o único lugar com os limites; os robôs só perguntam `pode(cota, quanto)` e anotam `gastou`):
   | cota | limite | como se conta (sem adivinhar) | 100% = |
   |---|---|---|---|
   | crédito do Claude | US$ 10 pré-pago | preço × palavras-pedaço (já existe) | degraus pagos pulados até recarregar |
   | Groq | o do próprio Groq, por dia | a RÉGUA DELE: cada resposta traz quanto sobra (cabeçalhos x-ratelimit-remaining) | pulado até virar o dia |
   | Cloud Run (Argus da nuvem) | 240 mil vCPU-s · 450 mil GiB-s / mês | cada trabalho soma vCPU × segundos ao terminar; antes de ligar, confere se a rodada cabe | o trabalho não liga |
   | Cloud Build (subir imagem) | 120 min / dia | o sobe.sh soma o tempo do build | "sobe amanhã" |
   | Test Lab | 30 min físico + 60 min virtual / dia | antes de mandar: cabem os 25 min da rodada? | "fica para amanhã" (regra 19) |
   | depósito de imagens | 0,5 GB | o sobe.sh já apaga a velha; confere o tamanho | não sobe a nova |
3. **80% → um aviso, uma vez por período**, pela mesma entrada da Central Stella (Pendências), no jeito do robô dono da cota. Ex.:
   "Cota do Argus na nuvem em 80% do mês (192 mil de 240 mil). Renova dia 1." · **100% → urgente** + o degrau fecha (tabela acima).
   Mesa com o PC desligado e a cota acabada: "Argus fora: PC desligado e a cota do mês acabou." (B8).
4. **Rede de segurança:** o alarme de gasto do Google (dono 02/12: "já existe") continua — se o livro errar, o Google avisa.

## Quem faz
ESBOCO: cerebro/cotas.py + a escada e o Argus da nuvem anotando + provas. NUVEM: a regra do `stella/cotas` (só os crachás da Stella e
do Argus somam; o dono lê) e a função que liga o trabalho pergunta `pode` antes. Só grátis; nada pago muda.

## O dono decide
1. Um livro só na nuvem? — UM SÓ, sem cópia (dono 06/12 00:11).  2. Os avisos de 80%/100% chegam como Pendência na Central Stella? — SIM (dono 06/12 00:10).

## FEITO (ESBOCO, 06/12 ~01:0x; prova_cotas 19/19, prova_cerebro 38/38)
work/stella/cerebro/cotas.py (a tabela + pode/gastou/regua/fecha/abre; CadernoNuvem = stellaCotas/<período> com incremento e
stellaPendencias/<id fixo> "só se não existe") · a escada anota no caderno (o gasto.json e o crédito no escada.json SAÍRAM), lê a régua
do Groq (x-ratelimit-*) e fecha o degrau no 429 / "sem crédito"; sem o caderno ligado, os pagos fecham e o Groq segue.
UM LUGAR SÓ para o que os robôs têm para o dono na nuvem: stellaPendencias/{id} {robo, titulo, sub, grave, em} — os avisos das cotas
E os casos do gravador (o app lê dali para a Central Stella).
Falta: NUVEM (regras de stellaCotas e stellaPendencias) e ligar o caderno no PC (cracha) e na nuvem (stellaPasse onde:nuvem).

## MELHORIA — APROVADA pelo dono 07/12 noite ("Sim, isso é maravilhoso"): A ESCADA SEGUE O PLANO DO MÊS — "eu quero investir PESADO na Stella"
Não é cota nova nem arquivo novo: MELHORA esta tabela (cerebro/cotas.py) e a escada oficial de 05/12. A conta é UMA SÓ (a do dono, esta
aqui); o PLANO muda com o mês, conforme o dinheiro e a necessidade (dono: "às vezes não posso pagar o Max, às vezes não preciso agora do
Max ou do Pro — é eficiência"; "para um conserto o Pro é suficiente; junto dinheiro e faço um mega projeto e compro o Max").
1. O PLANO DO MÊS é um dado só (sem plano · Pro · Max · Ultra), na mesma tabela; a Stella monta a escada por ele:
   | plano | as sessões e o Argus PROGRAMANDO (Claude Code) | o Argus e os robôs RESPONDENDO (API) |
   | sem plano | só em emergência: a reserva, com teto | grátis (PC + Groq) |
   | Pro | o limite do Pro (conserto) | grátis; a reserva só em emergência (o Pro não traz créditos de API) |
   | Max | o limite do Max (o mega projeto) | grátis → os US$ 100 do mês (expiram; usar antes da reserva) → a reserva |
   | Ultra | o limite do Ultra | grátis → os US$ 200 do mês → a reserva |
2. A RESERVA = os créditos de API que o dono COMPRA: só emergência, com TETO mensal (o limite de gasto da plataforma) e AVISO ao dono na
   1ª vez que for tocada no mês — substitui o "US$ 10 pré-pago" desta tabela. Os 80%/100% de sempre valem para cada degrau.
3. "Infinito" não existe; "previsível" sim: o plano tem limite de 5 horas e semanal; limite apertando sempre = subir de plano, não gastar
   a reserva. Atender CLIENTES (Lulinet, Laulinet) é sempre pela API (o plano é para o uso do dono).
4. Ordem do dono: espera a régua e a voz (prioridade); entra junto com as melhorias do cérebro.
5. DE QUEM É (dono 07/12 noite): "o Argus vai ser o PROGRAMADOR como as sessões, mas o CÉREBRO onde ele pega o plano do Claude, o Groq,
   o PC e as APIs é da STELLA". A escada, o plano do mês, os créditos, a reserva e as cotas moram no cérebro da Stella (cerebro/escada.py,
   cerebro/cotas.py) e valem para os 6 robôs; o Argus (e cada robô) só PEDE ao cérebro — nenhum robô tem chave, plano ou cota própria.

## FEITO — O PLANO DO MÊS, parte 1 do cérebro novo (ESBOCO 08/12, dono: "vamos lá"; prova_cotas 31/31, prova_cerebro 41/41)
cerebro/cotas.py: o PLANO é um dado só no caderno (página 'plano': plano sem/pro/max/ultra · dia em que renova · teto_reserva) —
poe_plano()/plano() · PLANOS = os créditos de API por ciclo (Max US$ 100, Ultra US$ 200; Pro e sem plano 0 — support.claude.com 08/12;
não passam de um ciclo para o outro) · sai o 'claude_usd' (US$ 10 pré-pago, página 'credito') e entram DOIS bolsos: claude_mes_usd
(página 'ciclo-AAAA-MM-DD', do dia em que o plano renova) e claude_reserva_usd (mês, teto do dono) · bolso(quanto, emergencia) =
'mes' → 'reserva' (só emergência; 1ª vez no mês = aviso) → None · os avisos do Claude são do TITAN (finanças) · sem_credito()/recarregou().
cerebro/escada.py: pensa(..., emergencia=False) gasta do bolso certo; o 'credit balance' fecha os dois. O padrão continua ate='Groq'
(regra 23): QUEM passa a usar o pago é a parte 2 (os degraus por pergunta).
Falta: NUVEM (as regras de stellaCotas: os campos e as páginas novas, o 'plano' que só o dono escreve, a pendência do Titan escrita
pelo crachá do cérebro) · o dono: o dia em que o Max renova, o teto da reserva e conferir se a chave do cofre é da organização ligada ao Max.
+ 08/12 (dono: "pode incluir"): a MEMÓRIA RÁPIDA do Claude entra na conta (escada.custo: escrita 1,25 × a entrada, leitura 0,1 ×) e a
CONFERÊNCIA DO TITAN (cotas.semanal: uma pendência por semana "eu contei US$ Y; o Console mostra quanto?" · cotas.confere_real(real):
diferença > 10% = aviso urgente para achar o motivo). prova_cotas 35/35, prova_cerebro 42/42. Falta ligar o semanal() no ciclo do PC.

## FEITO — OS DEGRAUS POR PERGUNTA, parte 2 do cérebro novo (ESBOCO 08/12, dono "sim"; prova_cerebro 46/46, prova_plantao 124/124)
escada.CONVERSA = Groq → PC → Haiku → Sonnet → Opus; o PC é RESERVA (escada.RESERVA: só responde quando o Groq não pôde — a dúvida do
Groq sobe, nunca desce para o menor). pede_stella.conversa: a resposta vem SEMPRE com "certeza" (0–1); abaixo de certeza_minima (0,7)
sobe um degrau; os pagos saem dos CRÉDITOS DO MÊS do plano (sem plano/sem créditos: pulados; a reserva nunca na conversa); ninguém com
certeza = fala a melhor resposta que tem (o robô nunca fica mudo). A pergunta leva O ANDAMENTO anotado (docs/status/sessoes: o que cada
sessão faz agora / terminou por último) — o "falta muito?" responde no degrau barato. Quem fala é o robô; o degrau fica por baixo.
Falta: o PC rodar a prova de raciocínio com o cérebro de verdade (só fica se 12/12) · a NUVEM refazer a imagem do Argus da nuvem
(o código novo + docs/status/sessoes na imagem, para o andamento) · ligar o plano de verdade no caderno (o dono: Max até 12/12 → Ultra).

## FEITO — A SOBRA QUE ESTUDA, parte 4 (a conta) (ESBOCO 08/12; prova_cotas 46/46)
cotas.sobra_estudo(agora, pendencias_do_dono, dono, ultimo, esperou_h): só nos 3 últimos dias do ciclo · o que o dono ainda deve usar =
o ritmo do ciclo × os dias que faltam × 1,3 (folga) · o ÚLTIMO pedaço (10% do mês) é sempre do dono ('estuda' ou 'guarda') · 1ª vez =
pendência do Titan "Sobraram créditos do mês… posso estudar?" · sim = estuda a sobra · não = zero · sem resposta em 24 h e sem
pendências do dono = estuda a sobra (nunca o último pedaço). Vale para os CRÉDITOS DE API do plano (contados pela Stella); a sobra do
USO DO PLANO (5 h / semana) entra quando o Argus ler a página de uso (parte 3). Falta ligar: quem chama a conta (o ciclo do PC) e o
estudo de verdade (work/esbocos/stella-estudo/).

## 09/12 — O ARGUS DA NUVEM MUDO ("Senhor, não consegui pensar agora") · diagnóstico da NUVEM–PC (esboço, nada mudado no código)
O caderno (lido 09/12 com o crachá do PC): plano max, dia 12 · ciclo-2026-11-12 claude_mes_usd 2,79 (sem _fechado) · 2026-12-09
groq 16 + groq_fechado · 2026-12-08 groq 67 + groq_fechado · saude vazia. A página é o dia em UTC (começa às 21:00 do dia anterior aqui).
1. **Por que o Groq fechou com 16:** o 16 é PEDIDOS (x-ratelimit-remaining-requests); o que acaba no grátis é o limite de PEDAÇOS do DIA
   (TPD) — por_dia() fecha só com "per day/(TPD)/(RPD)", então não é o minuto lido como dia. A pergunta do Argus tem ~8.500 letras
   (~2.500 pedaços, medido) + o pensamento escondido do gpt-oss; consultas repetem tudo; o ESTUDO SOZINHO da noite usa a faixa groq
   sem reserva para a conversa; e fecha('groq') fecha os DOIS modelos (o de visão e o de texto têm limites separados). Falta a prova:
   o fecha não guarda o motivo (o corpo do 429).
2. **Por que o Claude também não respondeu:** do PC, bolso = mes (deveria ter subido). O escritório não guarda o caminho da escada
   (ponte_stella.conversa devolve só texto/degrau; o vigia.atende engole o erro no caminho) — a causa se perdeu. Suspeitas, em ordem:
   (a) o olho na nuvem (GitHub Actions) usa a MESMA stella-anthropic e gasta FORA do caderno — limite de gasto da conta ("usage limits",
   sem "credit balance" → Pula sem fechar nada); (b) a versão latest da stella-anthropic (a "versão nuvem" de 09/12?) inválida (401);
   (c) o trabalho stella-mesa sem o segredo ligado (sobe.sh só liga o que existe na hora → "sem a chave"); (d) o crachá da casa falhando
   na nuvem (sem caderno, o pago é pulado de propósito).
**Proposta (para aprovar; conserto por dentro, regra 6b — dono da área: ESBOCO/cérebro):** (i) o caminho de cada resposta vai junto no
pedido respondido e no log (a próxima falha se explica sozinha); (ii) fecha('groq') guarda o motivo (100 letras do 429) e fecha SÓ o
modelo que recusou (groq:<modelo>); (iii) o estudo usa no máximo metade do dia do Groq (conta dos pedaços pelo 'usage' da resposta);
(iv) o olho na nuvem com chave própria (ou o gasto dele anotado no caderno).
**Precisa do dono:** o Console da Anthropic (conta pessoal): saldo, limite e uso de 09/12 por chave · os logs do trabalho stella-mesa
(Cloud Run, lafouch-stella) na hora da mensagem · `gcloud secrets versions list stella-anthropic --project lafouch-stella`.
