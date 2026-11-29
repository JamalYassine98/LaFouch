# Canal de teste do SITE — 6ª parte do canal de teste (esboço · IDEIAS · 28/11/2026)

Pedido do dono (28/11 23:56–23:57): "o LaFouch Teste é pra testar TUDO" — catálogo, ferramentas do site e, se precisar, o site inteiro.
Base: work/ideias/COMO-FAZER-CANAL-DE-TESTE.md (aprovado 16:59 + opção A 19:24). Ordem: DEPOIS das 5 fatias do app.
Tipo: por dentro (regra 6b) — nenhuma tela do lafouch.com muda. Só o site de teste mostra a marca "TESTE".

## A ideia em uma frase
Toda mudança do SITE vai primeiro para o site de teste; o lafouch.com só recebe O MESMO commit depois que ele passou
no LaFouch Teste e o dono disse PUBLICAR.

## 1. O site de teste
- Um ramo `teste` no repositório do site (catalogo). Publicar = enviar para o `teste` → a Cloudflare monta o site de teste
  num endereço fixo (o endereço de prévia do ramo `teste`).
- Promover = levar o MESMO commit do `teste` para o `main` (sem montar de novo, sem mudar arquivo) → lafouch.com.
  O que vai ao ar é exatamente o que foi testado (mesmo commit).
- Voltar atrás: promover o commit anterior.

## 2. Um lugar só decide "é teste" (como o src/01-canal.js do app)
- Um arquivo só no site (ex.: `js/lf-canal.js`) lê o endereço da página: endereço do site de teste → canal teste;
  lafouch.com → oficial. Dele saem: a nuvem (projeto "lafouch-teste" × real), a marca "TESTE · <versão>" e o relatório de erro.
  Nenhum outro arquivo do site testa "se é teste".
- Trava: o canal teste nunca escreve no projeto real (o mesmo da NUVEM para o app).

## 3. O LaFouch Teste abre o site de teste
- A loja dentro do app de teste (/loja/) passa a vir do site de teste, pelo mesmo atualizador da loja (src/97-atualiza-loja.js),
  escolhendo o endereço pelo src/01-canal.js. O app oficial continua com a loja do lafouch.com.
- Assim, no celular de testes, o dono testa tudo de verdade: catálogo, página da peça, carrinho, conta, provador, teste de leitura,
  atendente, temáticas — com a nuvem de teste (pedidos e clientes de teste, nada real).
- O site de teste inteiro também abre num link (PC ou qualquer celular), para testar quando precisar.

## 4. Relatórios e números (só no canal teste)
- Erros do site de teste (error / unhandledrejection, falha de tela) vão para a mesma área de testes da NUVEM (relatorios/),
  com a página, a ação, a versão do site e a foto da tela.
- Ferramentas mandam números de uso (sem imagem): provador (formato, largura do rosto, ângulo da cabeça, quadros por segundo,
  luz), teste de leitura (passos, grau final), atendente (perguntas sem resposta). As sessões leem por tools/relatorios.py.
- O lafouch.com não tem esse arquivo (nada sai do celular do cliente para relatórios).

## 5. Passar no teste e publicar (regra 20 continua)
Uma versão do site está "boa no teste" quando: a porta do site deu SELO para o commit + o LaFouch Teste abriu o site de teste sem
relatório de erro novo + OK ESBOCO. Então o dono diz PUBLICAR e o mesmo commit vai ao lafouch.com.

## Fatias (depois das 5 do app; uma por vez, com porta rápida; completa + selo no fim)
6a. SITE: `js/lf-canal.js` + ramo `teste` + promover pelo mesmo commit (a regra 20 passa a publicar no `teste`).
6b. APP: a loja do LaFouch Teste vem do site de teste (escolha pelo src/01-canal.js).
6c. NUVEM + SITE: relatórios e números do site de teste na área de testes; o site de teste usa o projeto "lafouch-teste".

## Apaga o que substitui (regra 12d)
- A publicação direta do site no ar a cada envio sai: publicar = site de teste; ir ao ar = promover.

## Trava no Argus (regra 12e)
1. O lafouch.com nunca usa a nuvem de teste nem tem o relatório; o site de teste nunca escreve no projeto real.
2. Promover não monta de novo: o commit no ar = o commit testado.
3. "Se é teste" só existe em `js/lf-canal.js` (site) e `src/01-canal.js` (app).

## O que o dono faz
Nada de novo: testar no LaFouch Teste (ou no link do site de teste) e dizer PUBLICAR.

## Não testado
Estudo e desenho. Nada rodado.
