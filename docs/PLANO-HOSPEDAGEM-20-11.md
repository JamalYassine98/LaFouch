# Plano da hospedagem (20/11/2026 23:59, NUVEM — só estudo, nada mudado)

## Correção primeiro
A minha lista FALTA-PARA-LANCAR dizia que o site ainda estava no GitHub Pages. **Errado:** o dono já mudou o SITE para a **Cloudflare Pages** em 16/11 (docs/SITE-COMO-FUNCIONA.md, 16/11 15:15). lafouch.com e www.lafouch.com estão lá, ativos.

## O que ainda está no GitHub Pages
**O APP** (pasta `www/` do repositório LaFouch, workflow `publicar-app.yml`), incluindo a cópia do site do modo loja (`www/loja`).
- O APK e o instalador do Windows trazem o app dentro deles (o endereço interno é do próprio aparelho). Do GitHub Pages eles só BAIXAM AS ATUALIZAÇÕES: `UPD_URL = 'https://jamalyassine98.github.io/LaFouch/'` em src/97-atualiza.js.
- Tamanho: 21 MB, 123 arquivos. Hoje sai uma publicação por versão (10 só em 20/11).

## Precisa mudar?
As regras do GitHub Pages dizem que ele não pode ser usado para loja ou site voltado a vender. O app é a ferramenta da loja, e o modo loja mostra o catálogo para a cliente: não é a vitrine pública, mas é trabalho da loja. Para não depender disso, a recomendação é tirar também o app do GitHub Pages antes de lançar.

## Para onde: as duas opções
| | **A. Firebase Hosting** (recomendado) | B. Cloudflare Pages (como o site) |
|---|---|---|
| Configuração | Nenhuma conta nova: o projeto Firebase já existe e a conta de publicação do GitHub já tem a permissão de Hosting (firebase.developAdmin) | 2º projeto na Cloudflare + uma chave da Cloudflare nos segredos do GitHub (o dono cria) |
| Limite que pesa | Grátis até 10 GB guardados e 360 MB/dia de download (depois US$ 0,15/GB). O app tem 21 MB e só os aparelhos do dono baixam: fica muito longe do limite | 500 publicações por mês **na conta toda**, somando com o site. O app publica até 10 vezes por dia: estoura em poucos dias (a não ser publicando por "envio direto", que ainda precisa ser confirmado) |
| Endereço | lafouch-2f6bd.web.app (ou app.lafouch.com, se quiser, apontando o DNS na Cloudflare) | lafouch-app.pages.dev (ou app.lafouch.com) |
| Publicar | O mesmo workflow da nuvem ganha a opção "app" | Workflow novo |

## Como fazer (opção A), em partes — cada parte consultando o dono
1. ✅ **21/11 08:05 (run 44897070745)** — **NUVEM:** `firebase.json` ganha `hosting` com a pasta `www`; o workflow `publicar-nuvem` ganha a opção `app`; primeira publicação; conferir no ar que app.js, style.css e version.json abrem no endereço novo (sonda). Nada muda para os aparelhos ainda.
2. **APP:** `UPD_URL` passa para o endereço novo; `publicar-app.yml` passa a publicar no Firebase (sai o GitHub Pages). Como tudo é teste (dono 20/11 15:28), sem período de transição: gerar o APK novo e reinstalar nos aparelhos.
3. **Dono:** instalar o APK novo (e o instalador do Windows, se usar), e no fim desligar o GitHub Pages do repositório (Settings › Pages).
4. **Opcional:** `app.lafouch.com` apontando para o Firebase (um registro no DNS da Cloudflare).

Riscos: (1) um aparelho com o APK velho para de receber atualização quando o GitHub Pages desligar → por isso a parte 3 vem por último; (2) se o app for aberto pelo navegador (não pelo APK) no endereço antigo, os dados guardados só no aparelho não vão junto para o endereço novo; o que está na nuvem volta sozinho.

## Decisão do dono
21/11 08:00 — "Aprovado A, parte 1 agora e o resto no fim": Firebase Hosting. Parte 1 no ar (lafouch-2f6bd.web.app, em paralelo; nada mudou nos aparelhos). Partes 2 e 3 só no fim, antes de lançar.

## 08/12 — Hosting dos dois projetos pronto (NUVEM, pedido do dono; nada novo no ar do oficial)
- **Endereços:** oficial `https://lafouch-2f6bd.web.app` · teste `https://lafouch-teste.web.app` (alvo `app` nos dois, no `.firebaserc`).
- **Um lugar só:** o bloco `hosting` mora só no `firebase.json` (o `firebase.teste.json` não tem hosting). Antes de toda publicação o
  `predeploy` roda `tools/hosting-montar.py`, que monta `.hosting/` (fora do git): o `www/` inteiro + `apk/<o APK mais novo do canal>`
  (oficial `LaFouch-<N>.apk`, teste `LaFouch-Teste-<N>.apk`, tirados de `~/LaFouch-apks`, ou `LF_APKS`) + `apk/ultimo.json`
  (`n`, `arquivo`, `tam`, `sha256`) — o substituto da release "apk" do GitHub.
- **Cache:** sem cache (revalida pelo ETag) em sw.js, version.json, index.html, app.js, style.css, loja/** e apk/ultimo.json;
  o APK com nome de versão = cache de 1 ano, tipo `application/vnd.android.package-archive`.
- **Travas:** o oficial só publica com `LF_HOSTING_OFICIAL=sim` (o PUBLICAR do dono; o robô `publicar-nuvem` opção `app` já põe);
  se o ar já tem APK e não há nenhum aqui, para (o Hosting troca o site inteiro e apagaria o APK; `LF_SEM_APK=sim` se for isso).
- **Publicar:** teste `firebase deploy --only hosting:app --project teste` · oficial `LF_HOSTING_OFICIAL=sim firebase deploy --only hosting:app --project default`.
- **Provado 08/12:** dry-run no oficial ok; canal de prévia no teste (`prova-hosting`, some em 1 dia) com version.json, app.js,
  style.css, sw.js, loja/loja.html, apk/ultimo.json e o APK 647 abrindo com os cabeçalhos certos. O ar do teste segue "Site Not Found"
  e o do oficial segue a cópia de 21/11 (v590), que nenhum aparelho lê (o UPD_URL ainda é o GitHub Pages).
- **Falta (APP, com esboço):** UPD_URL (src/97-atualiza.js) e o APK novo (src/97-atualiza-apk.js lê a release do GitHub) passarem
  para estes endereços, por canal; só então publicar o conteúdo no ar.
- **08/12 (2ª parte, pedido da APP):** (1) **CORS** `Access-Control-Allow-Origin: *` em tudo (`**`), igual ao GitHub Pages. Seguro: são arquivos
  públicos, sem cookie nem login; o `*` só deixa o app (https://localhost, a mesa) ler com fetch() o que qualquer um já baixa. Sem cache
  também em sessoes.json e esbocos/**. (2) **Pacote:** depois de copiar o www/, o `hosting-montar.py` chama `node tools/canal.js hosting <canal> .hosting`
  (da APP: www-<v>.zip + version.json com zip/soma; no teste, sessoes.json + esboços); se ele falhar, a publicação para. O app vem de
  `LF_APP=<pasta do ramo>` (padrão este projeto); o firebase.json e as travas sempre daqui. Teste a partir do ramo da APP:
  `LF_APP=D:/Dev/LaFouch-app-hosting firebase deploy --only hosting:app --project teste`.
  **Neste PC não há `gh` nem `zip`:** o `canal.js hosting` só baixa o pacote (usa `gh`, ou `LF_GUARDA=<pasta>`); o `zip` só entra ao FAZER o
  pacote (`canal.js teste`/`pacote.js`). Sem instalar nada: guarda local (`LF_GUARDA`) e o zip pelo próprio Node/Python (é da APP).
  Provado no canal de prévia do teste com um pacote v668 de prova (guarda na pasta temporária): CORS em tudo, version.json com zip+soma, soma do zip confere.
- **08/12 noite (APP–PC) — robô `publicar-app` (ramo app/atualiza-ao-vivo) publica também o Hosting do TESTE:** Hosting → conferir no ar
  (versão, soma do zip e do APK) → Pages /teste/; se o Hosting falha, o Pages não publica. firebase.json e travas do main, app do ramo (`LF_APP`),
  APK de teste mais novo da release "apk". **No ar 08/12:** a NUVEM abriu a ponte do teste para o ramo; a rodada 48174750811 terminou em falha (o Pages ficou na v667)
  e a rodada nova 48176349741 passou: v668 no Hosting do teste e no Pages /teste/, mesma soma; oficial segue v641.
