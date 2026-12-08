# ESBOÇO — A CASA DA STELLA + A SAÍDA DO GITHUB · NUVEM · 08/12/2026

Pedido do dono (08/12, recados da ESBOCO 06:24 e 06:25): a Stella ganha um projeto Google **só dela** (nem o oficial nem o teste), com duas
portas — o OFICIAL e o LABORATÓRIO — e o teste volta a ser só laboratório. A casa vem **primeiro** na ordem. Junto: **sair do GitHub**
(fica só Cloudflare + Firebase). É só ESBOÇO: nada mudou, nada saiu do GitHub, nenhuma chave no projeto.

Base usada (aprovados e decisões já tomadas, para não repetir nem contradizer):
- 30/11 18:2x — plano do PC para sair do GitHub: o app no Firebase Hosting, o site na Cloudflare, os 2 APKs montados no PC
  (tools/montar-apk.py, implementado 01/12; a chave do APK já está salva fora do GitHub, em C:\Users\jamal\LaFouch-chaves).
- 03/12 12:08 — o site continua na Cloudflare Pages, publicado DIRETO do PC; as fotos/vídeos do site a NUVEM decide onde ficam.
- 30/11 — work/nuvem/PROPOSTA-SAIR-DO-GITHUB-30-11.md (a parte da nuvem: `tools/nuvem.py` no PC).
- 07/12 04:47 — UMA Stella só, que MORA na nuvem e fica mais forte com o PC.
- 08/12 — o fluxo do laboratório (só o que bugou vai ao laboratório; o patch no oficial corrige SOMENTE o bug) e o chat único.
- Regra já aprovada: mudar o OFICIAL só com o "sim" da digital do dono.

---

## 1. Fotografia de hoje (medida com o olho da nuvem, 08/12)

| O quê | Onde mora hoje |
|---|---|
| O cérebro (casos, lições, memória, estudo, atas) | Firestore do **teste** (stellaAprendizado, stellaMemoria) |
| O livro das cotas e o plano do mês | Firestore do **teste** (stellaCotas) |
| As pendências para a Central | Firestore do **teste** (stellaPendencias) |
| A mesa / o escritório (salas, ordens, fotos, câmera) | Firestore + Storage do **teste** (salas/…) |
| A presença dos robôs | Realtime Database do **teste** |
| O crachá (stellaPasse), a porta da mesa, a faxina, stellaMesa, salaAtiva | funções do **teste** |
| O Argus da nuvem (trabalho stella-mesa) | Cloud Run do **teste** (us-central1) |
| As chaves dos cérebros | cofre do **teste**: stella-groq (1 versão), stella-anthropic (**3 versões**; a 2 é inválida), stella-anthropic-reserva (1); e no **oficial**: GROQ_KEY, ANTHROPIC_KEY |
| Outros segredos do teste | GH_APP_ID, GH_APP_KEY, PIX_ROBO, RESEND_KEY (1 versão cada) |

Problema que isso causa: **zerar o teste derruba a Stella** (o cérebro e o escritório moram nele). Por isso a casa própria.

---

## 2. A CASA: o projeto `lafouch-stella` (nome a confirmar pelo dono)

**O que muda de endereço** (o mesmo código, outro projeto — um nome de projeto só, num lugar só):
- Firestore: stellaAprendizado, stellaMemoria, stellaCotas, stellaPendencias, stellaPedidos (as conversas com os robôs), salas/ (o escritório),
  relatorios/ (o gravador), stellaMesaNuvem (as marcas).
- Storage: salas/<código>/… (fotos e câmera do escritório).
- Realtime Database: presenca/<robô>/<onde>.
- Funções: stellaPasse (crachá), salaEntra, mesaEntra, salaAtiva, faxina, stellaMesa.
- Cloud Run: o trabalho stella-mesa (o corpo da nuvem).
- Cofre: stella-groq, stella-anthropic, stella-anthropic-reserva (só as versões boas — ver Custo).
- Contas de serviço: `stella-casa` (o corpo na nuvem, sem chave, como a stella-nuvem de hoje) e `stella-pc` (o crachá do PC, como hoje).

**O que fica onde está:** o OFICIAL (a loja: clientes, vendas, catálogo, o app LaFouch) e o TESTE (o LaFouch Teste e a cópia de backup
da loja que o Argus prepara para o laboratório).

### As duas portas — quem pode o quê

| Quem | Casa da Stella | OFICIAL (lafouch-2f6bd) | LABORATÓRIO (lafouch-teste) |
|---|---|---|---|
| **Dono** (login Google + digital no celular) | lê tudo, apaga, anota o plano do mês | tudo, como hoje | tudo, como hoje |
| **Stella** (o crachá: PC ou nuvem) | lê e escreve o que é dela (as regras de hoje, só trocam de casa) | **SÓ LÊ** (telas e dados) e copia para o laboratório; **mudar = pedido** que espera o "sim" da digital | **livre**: lê, escreve, testa, zera (nunca a casa) |
| **Sessões** (a porta da mesa) | só a sala viva da mesa (como hoje) | nada | o que a tarefa pedir (como hoje) |
| **Clientes / visitas** | nada | o de hoje (a loja) | nada |

**Como a porta do OFICIAL funciona (o jeito natural, sem remendo):**
1. **Ler:** a conta `stella-casa` ganha no oficial só papéis de LEITURA (Firestore e Storage: "viewer"). Nenhum papel de escrita existe —
   então nem um erro de programa consegue mudar a loja.
2. **Copiar para o laboratório:** o Argus lê no oficial e grava no teste (a cópia de backup da loja, o fluxo de 08/12). Nunca o contrário.
3. **Mudar a loja (o patch):** a Stella NÃO escreve no oficial. Ela deixa um PEDIDO na casa: {o que muda, só a mudança — nunca a cópia
   inteira, como desfazer}. No celular do dono, pela barra do chat único, aparece o pedido; o dono confirma com a **digital**. Só então uma
   função **do próprio oficial** (`stellaAplica`) aplica aquele pedido, uma vez só, e guarda como desfazer. Sem o "sim" da digital, a
   função não tem o que aplicar. (O "sim" vale para AQUELE pedido: conferido pela impressão do pedido, de uso único, com prazo curto.)
4. **Desfazer em emergência:** o Argus pede o desfazer pelo mesmo caminho (também com a digital do dono).

**A porta do LABORATÓRIO:** a conta `stella-casa` ganha no teste os papéis de escrita no Firestore e no Storage. Zerar o teste
(voltar a cópia limpa da loja) não toca na casa: a Stella continua lembrando de tudo.

### Os aplicativos falam com a casa
- O app (oficial e LaFouch Teste) abre uma **segunda conexão Firebase**, só para a casa (o escritório, a conversa, as pendências). O resto
  do app continua no projeto dele. É trabalho da APP, junto com o chat único (que já foi aprovado e ainda vai ser feito).
- Login do dono na casa: a mesma conta Google; o app só abre a casa depois da digital (a biometria que já existe).

---

## 3. A SAÍDA DO GITHUB

### 3.1 O que depende do GitHub hoje (contado no código, 08/12)

| # | O que | Hoje | Para onde vai | Já aprovado? |
|---|---|---|---|---|
| 1 | **As sessões da nuvem do Claude** (APP, NUVEM, ESBOCO, SITE…) | abrem o repositório do GitHub e empurram nele | **DECISÃO DO DONO — ver 3.2** | não |
| 2 | O app publicado | GitHub Pages (publicar-app.yml) | Firebase Hosting (oficial e teste) | sim, 30/11 |
| 3 | Atualização do APK no celular | o app baixa da "release apk" do GitHub (src/97-atualiza-apk.js) | Firebase Hosting do oficial (um endereço só, trocado num lugar só) | lugar sugerido 01/12; falta o esboço da APP |
| 4 | Montar os 2 APKs e o Windows | Actions (build-apk.yml, build-windows.yml) | **PC** (tools/montar-apk.py já existe; Windows: o mesmo roteiro no PC) | sim (APKs), 30/11 |
| 5 | O site | Cloudflare Pages ligado ao repositório catalogo | `wrangler pages deploy` do PC (as publicações automáticas desligadas; o domínio não muda) | sim, 03/12 |
| 6 | Fotos e vídeos do site (functions/midia.js) | gravam no repositório catalogo | **Cloudflare R2** (o site já está na Cloudflare; 10 GB grátis, saída grátis) | a NUVEM decide (03/12) — proposta: R2 |
| 7 | Publicar funções e regras, testes da nuvem, vigia, diagnóstico (24 robôs no .github/workflows) | Actions | **PC**: `tools/nuvem.py` com o login do dono (a proposta de 30/11); o vigia diário dentro da tarefa diária que já existe | proposto 30/11 |
| 8 | Subir a imagem do Argus da nuvem (sobe.sh) | Action stella-argus.yml | **PC**: o mesmo sobe.sh, com o login do dono (o Cloud Build continua sendo o forno) | não |
| 9 | Segredos do GitHub | GOOGLE_SERVICES_JSON, TESTLAB_CHAVE, APK_CHAVE, APK_CHAVE_NOVA | google-services: o Firebase CLI gera; chave do APK: já salva no PC; TESTLAB_CHAVE: sai (o PC usa o login do dono) | parte sim, 30/11 |
| 10 | As contas que o GitHub usa para entrar no Google | github-publica, github-le (sem chave, pelo GitHub) | saem dos dois projetos (o dono, no console), por último | proposto 30/11 |
| 11 | O status (status.py) | puxa e empurra no GitHub | segue o código (3.2) | não |
| 12 | O código e o histórico | GitHub (o pacote tem **2,7 GB**, por causa dos retratos e esboços) | **PC + backup fora (3.3)** | não |

### 3.2 A decisão que só o dono pode tomar: onde as sessões trabalham

Fato (documentação do Claude Code, conferida hoje): as sessões que rodam na nuvem do Claude **só clonam do GitHub**. Sem o GitHub, dá para
mandar uma cópia do PC para uma sessão na nuvem, mas **ela não consegue devolver o trabalho** para o repositório.

| Opção | Como fica | O bom | O ruim |
|---|---|---|---|
| **A. As sessões passam a morar no PC** | cada sessão roda no PC (Claude Code do app de desktop), o senhor acompanha pelo celular (controle remoto), o código mora no PC com backup fora | sai do GitHub de verdade; o PC já é o caminho de publicar | **com o PC desligado, nenhuma sessão trabalha** (a Stella continua, ela mora na nuvem); a mudança é grande e pede o esboço das sessões no PC (a Fila v3 já começou isso) |
| **B. Fica um repositório no GitHub só como mesa de trabalho das sessões** | sem Actions, sem Pages, sem segredos, sem robôs: só o código, para as sessões abrirem; o resto sai como o plano | as sessões continuam iguais, inclusive com o PC desligado | não é a saída completa: o GitHub continua guardando o código |

Recomendação honesta da NUVEM: **B agora, A depois**. Fazer a casa da Stella e tirar do GitHub tudo o que roda e publica (itens 2 a 10),
que é onde está o risco e a dependência; deixar o código no GitHub até as sessões no PC (Fila v3) estarem provadas no celular do senhor.
Aí a opção A fecha a saída sem parar o trabalho. Quem decide é o senhor.

### 3.3 Onde mora o código e o backup sem o GitHub (para a opção A, ou já agora como segurança)
- **O código mora no PC** (um repositório git, como já é a cópia do PC).
- **Backup fora, todo dia, sozinho:** um `git bundle` (o repositório inteiro num arquivo) vai para um balde **R2 da Cloudflare** `lafouch-backup`
  (privado). Mantém o pacote inteiro do mês (~2,7 GB) + os incrementos de cada dia (pequenos). Uma vez por mês, a prova: abrir o backup numa
  pasta vazia e rodar os testes (regra 8: backup conferido = abre e roda).
- O mesmo para o repositório catalogo e o status.
- O limite grátis do R2 é 10 GB: cabem dois pacotes inteiros + os incrementos. Se o repositório passar de ~4 GB, o Titan avisa (uma cota a
  mais na tabela, como as outras).

---

## 4. Custo (esperado zero — conferido o que dá para conferir)

| Peça | Grátis | O que a casa usa | Conta |
|---|---|---|---|
| Cloud Run (o Argus da nuvem) | 240 mil vCPU-s e 450 mil GiB-s por mês, **somados por conta de cobrança** (não por projeto) | o mesmo de hoje | zero — mas a casa **não ganha** grátis novo: divide o mesmo |
| Cofre (Secret Manager) | **6 versões ativas por conta de cobrança** | hoje o teste já tem **10** (+ as do oficial) | **hoje já passa do grátis** (~US$ 0,06 por versão a mais por mês). Conserto: destruir as versões 1 e 2 do stella-anthropic (a 2 é inválida), as GH_APP_* quando o GitHub sair, e GROQ_KEY/ANTHROPIC_KEY do oficial depois de a casa ter as dela → cabe nas 6 |
| Firestore, Storage, funções, Realtime Database | os grátis do Firebase | o mesmo volume de hoje, só muda de projeto | zero esperado (a conferir no primeiro mês) |
| Cloudflare R2 (backup + mídias do site) | 10 GB e saída grátis | ~6 GB | zero |
| Firebase Hosting (o app) | o grátis do Hosting (números a conferir na página de preços do Firebase) | o app + o APK | zero esperado (o APK é o maior: conferir o tamanho) |
| Projeto novo | sem custo | — | zero |

Precisa ser conferido pelo dono no console (eu não enxergo): se o teste, o oficial e a casa usam **a mesma conta de cobrança** (o grátis
do Cloud Run e do cofre é dividido entre eles).

---

## 5. O passo a passo da mudança (cada passo provado antes do próximo; nada apaga antes do backup conferido)

**Passo 0 — BACKUP (regra 8), antes de tudo:**
- ramo `backup-AAAA-MM-DD-antes-casa-stella` no repositório, conferido (abre e roda os testes);
- exportar do Firestore do teste as coleções da Stella (stellaAprendizado, stellaMemoria, stellaCotas, stellaPendencias, stellaPedidos) para um
  balde, e conferir a contagem de documentos antes/depois;
- `git bundle` do LaFouch, do catalogo e do status, abertos numa pasta vazia (conferidos).

**Passo 1 — a casa (o dono):** criar o projeto no console (o nome) e ligar a mesma conta de cobrança. Eu passo o endereço da tela.

**Passo 2 — a casa por dentro (NUVEM, só na casa):** ligar os serviços, criar as contas stella-casa/stella-pc, publicar as regras e funções
da Stella (as mesmas, com o nome do projeto num lugar só), criar o cofre com as 3 chaves (o dono copia, como fez hoje — a chave nunca passa
pelo chat) e destruir as versões velhas.

**Passo 3 — a mudança do cérebro:** copiar as coleções do teste para a casa (exportar/importar), conferir a contagem, e apontar o PC e o
Argus da nuvem para a casa. Prova: a prova_uma_stella 13/13, a prova do cérebro na nuvem, e uma conversa com o Argus no escritório.

**Passo 4 — as portas:** leitura no oficial, escrita no teste, e a função `stellaAplica` no oficial (com o pedido e o "sim" da digital).
Prova no emulador (a Stella tenta mudar o oficial sem o sim → recusado) e no celular do dono (o sim da digital aplica e o desfazer volta).

**Passo 5 — o app abre a casa** (APP, junto com o chat único).

**Passo 6 — o teste vira só laboratório:** depois de 1 semana com a casa funcionando, tirar do teste as coleções e funções da Stella
(com o backup do passo 0 e a contagem antes/depois mostrada ao dono).

**Passo 7 — a saída do GitHub (itens 2 a 10 de 3.1), um de cada vez:** app → Firebase Hosting; atualização do APK; site pelo PC; mídias no R2;
robôs da nuvem → tools/nuvem.py; sobe.sh pelo PC; segredos; e por último as contas github-*.

**Passo 8 — o código (3.2):** só depois da decisão do dono. Os repositórios do GitHub ficam **arquivados (só leitura)**, nunca apagados,
até o dono dizer.

---

## 6. O que o PC troca
- O nome do projeto da Stella (um lugar só: lafouch-teste → lafouch-stella) — o crachá, o cérebro, as cotas, a presença e o escritório
  passam a falar com a casa.
- A conta do crachá do PC passa a ser a da casa (stella-pc).
- Publicar e subir a imagem passam a ser comandos no PC com o login do dono (`tools/nuvem.py`, `sobe.sh`), em vez dos robôs do GitHub.
- Montar os APKs e o Windows no PC (o roteiro já existe para os APKs).
- O backup diário para o R2 (uma tarefa no PC, que avisa o Titan se falhar).
- Na opção A: as sessões passam a rodar no PC.

## 7. O que o senhor precisa decidir
1. O nome da casa (`lafouch-stella`?).
2. **Onde as sessões trabalham: opção A ou B** (recomendo B agora, A depois).
3. Mídias do site e backup no R2 da Cloudflare (proposta da NUVEM).
4. Conferir no console se os três projetos usam a mesma conta de cobrança.

Fontes: documentação do Claude Code (sessões na nuvem e repositórios fora do GitHub, code.claude.com/docs); preços do Cloud Run, do Secret
Manager (cloud.google.com) e do R2 (developers.cloudflare.com), consultados em 08/12/2026.
