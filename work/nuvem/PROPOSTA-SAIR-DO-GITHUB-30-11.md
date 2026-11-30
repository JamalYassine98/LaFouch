# Parte da NUVEM na saída do GitHub — proposta · 30/11/2026

Decisão do dono (30/11): tirar o GitHub da equação (Firebase/Cloudflare). Esta é só a parte da NUVEM (functions/ e as regras).
Onde o código e o status passam a morar é da sessão do PC ("PC · ferramentas"). Nada feito ainda: é proposta.

## O que o GitHub faz hoje pela nuvem
| Robô do GitHub | O que faz | Para onde vai |
|---|---|---|
| publicar-nuvem.yml | testes + publica funções/regras (loja e teste), sonda, roda a limpeza | **PC** (`tools/nuvem.py publicar`) |
| argus-nuvem.yml | regras no emulador × retrato + testes com os pacotes | **PC** (o mesmo comando, antes de publicar) |
| conferir-nuvem.yml / vigia-nuvem.yml (todo dia 06:37) | sonda, erros de 24 h, selo → recado VIGIA | **Firebase** (dentro da tarefa diária que já existe) |
| teste-compra.yml, teste-cupom.yml | provas de verdade na nuvem | **PC** (`tools/nuvem.py prova compra/cupom`) |
| ler-teste.yml | lê os relatórios do LaFouch Teste | **PC** (`tools/nuvem.py relatorios`) |
| configurar-teste.yml, app-android-teste.yml | ajustes do projeto de teste | **PC** (só quando precisar) |
| functions/midia.js | grava as fotos/vídeos do site no repositório `catalogo` do GitHub | **depende de onde o site vai morar** (ver item 5) |

## Proposta, em partes (cada uma testada antes da próxima)
1. **Um comando só no seu PC: `python tools/nuvem.py`** (um lugar só, regra 12c). Usa o seu login do Firebase (`firebase login`, uma vez),
   então nenhuma chave fica no projeto (regra 22). As contas sem chave do GitHub deixam de ser necessárias.
   - `publicar teste|loja [funcoes|regras|tudo]` faz o mesmo caminho de hoje:
     1. a loja só aceita o ramo principal;
     2. roda os testes das funções;
     3. passa as regras no emulador e confere com o retrato;
     4. publica;
     5. roda a sonda;
     6. anota o resultado no status.
   - Precisa no PC: Node 22, Java 21 (para o emulador) e firebase-tools.
   - **Quem aperta:** você mesmo, ou eu pelo seu PC. Esta conversa já está ligada ao app do Claude no seu computador, então eu rodo o comando
     lá depois do seu "PUBLICAR", e você vê o resultado.
   - Começa pelo teste (lafouch-teste). A loja real só depois de 1 publicação boa no teste.
2. **Vigia sem GitHub:** a conferência diária vai para dentro da tarefa diária que já existe (`limpeza`, 04:00), em vez de um agendamento novo.
   - Motivo: o Cloud Scheduler dá **3 tarefas grátis por conta de cobrança, e não por projeto**; cada uma a mais custa US$ 0,10 por mês. [1]
     A loja já usa 2 (`limpeza` e `presentes`).
   - O resultado fica em `vigia/<dia>` (só você lê). Se algo der errado, chega um aviso no celular; se estiver tudo certo, nada chega.
   - O status lê o resultado pelo comando do PC.
3. **Provas e relatórios pelo PC:** `prova compra`, `prova cupom` e `relatorios` com o seu login, igual hoje, só que sem o GitHub no meio.
4. **Teste mais leve:** no lafouch-teste, as tarefas agendadas (`limpeza` e `presentes`) não precisam rodar todo dia. Publicar o teste sem elas
   economiza tarefas do Scheduler, caso as duas contas usem a mesma cobrança (a confirmar no console: Faturamento).
5. **midia.js** (fotos e vídeos do site): hoje grava no GitHub (repositório `catalogo`). Quando o SITE e o PC decidirem onde o site mora
   (Cloudflare, ou o Storage do Firebase), a NUVEM troca o destino num lugar só. Até lá, fica como está.
6. **Desligar o GitHub da nuvem** (no fim, com backup antes — regra 8):
   - tirar as contas `github-publica` e `github-le` dos dois projetos (você, no console);
   - mover os robôs da nuvem para work/obsoletos/;
   - só depois de 1 semana com o PC funcionando.

## O que muda para você
- Publicar: no lugar de "eu rodo o robô do GitHub", fica "eu rodo `tools/nuvem.py` no seu PC" (ou você roda). O PC precisa estar ligado na hora.
- Sem custo novo: nada de agendamento extra, nada de serviço pago.
- Não recomendo o Cloud Build ("pelo Firebase"): ele também cobra por tempo de máquina e precisaria de outro lugar para o código. O PC já
  está ligado o dia todo e tem energia de reserva.

## Depende de outros
- **PC · ferramentas:** onde o código e o docs/STATUS.md moram sem o GitHub (o status.py hoje faz git pull/push no GitHub).
- **SITE:** onde ficam as fotos e vídeos (item 5).

## Fontes
[1] Google Cloud — Cloud Scheduler pricing: https://cloud.google.com/scheduler/pricing
