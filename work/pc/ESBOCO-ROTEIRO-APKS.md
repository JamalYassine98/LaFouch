# Esboço — montar os 2 APKs neste PC, sem o GitHub (PC · ferramentas, 01/12/2026)

Passo 5 do plano aprovado em 30/11. Só esboço: nada implementado e nenhum APK gerado.
APK só quando o dono pedir (regra 21).

## O jeito natural (regra 12)
- **Um lugar só:** um roteiro `tools/montar-apk.py` faz o que o `build-apk.yml` faz hoje, passo a passo e na mesma ordem.
  Quando o GitHub sair, o `build-apk.yml` vai para work/obsoletos/. Os passos não ficam escritos em dois lugares.
- **A variante vem da APP:** o oficial × o LaFouch Teste é decidido pelo `tools/canal.js` que a APP está fazendo
  (work/ideias/COMO-FAZER-CANAL-DE-TESTE.md, Fases 2+3). O roteiro só chama `--canal oficial|teste` e não repete a regra.
  Antes de a APP terminar, só existe o oficial.
- **A chave nunca fica aberta no disco:** o roteiro abre o `C:\Users\jamal\LaFouch-chaves\chave-nova.enc` numa pasta temporária,
  pedindo a frase ao dono (ou ao gerenciador de senhas), assina e apaga a cópia aberta no fim, mesmo se der erro.

## O que o roteiro faz (`python3 tools/montar-apk.py --canal oficial`)
1. Confere o que precisa: o main limpo, `node build.js --check` ok, o Android SDK, o Java e o `chave-nova.enc`.
   Se faltar alguma coisa, para e diz o quê.
2. Roda `tests/run.py`, como o robô fazia. Se falhar, não monta.
3. Monta numa pasta temporária fora do projeto (nunca suja a pasta de trabalho): `npx cap add android`.
4. `google-services.json` direto do Firebase pelo login do dono (`firebase apps:sdkconfig`):
   oficial = lafouch-2f6bd / com.lafouch.app · teste = lafouch-teste / com.lafouch.app.teste. Confere o projeto e o pacote,
   igual à trava de hoje. Sai o segredo GOOGLE_SERVICES_JSON.
5. Os mesmos ajustes de hoje: sons, permissões (câmera, avisos, biometria), impressoras (`tools/patch-android-impressora.py`),
   cor da janela (`tools/patch-android-tema.py`), ícone das notificações e ícone do app (para se faltar algum).
6. `npx cap sync android` → `gradlew assembleDebug`, assinado com a chave aberta na hora.
7. Confere a assinatura do APK: o SHA1 tem de ser D4:73:0F:…:23:62:E9. Se for outro, apaga o APK e avisa.
8. Entrega em `C:\Users\jamal\LaFouch-apks\LaFouch-<N>.apk` (ou `LaFouch-Teste-<N>.apk`), fora do projeto.

## O que precisa decidir antes (não é da PC)
- **De onde o app baixa o APK novo:** hoje o app instalado acha o `LaFouch-<N>.apk` na release "apk" do GitHub.
  Sem o GitHub, ele precisa de outro lugar (sugestão: o Firebase Hosting, junto com o app). Isso é da APP, com esboço.
- **Java:** o robô usa o JDK 17 e este PC tem o 21. A 1ª montagem mostra se o 21 serve; se não, o JDK 17 entra (com "sim").

## A conferir na 1ª montagem (com o pedido do dono)
- Assinar com a chave da pasta temporária usando as opções `android.injected.signing.*` do Gradle (as do Android Studio).
  Se não funcionar com o debug: copiar a chave para `%USERPROFILE%\.android\debug.keystore` só durante a montagem e apagar no fim.
- O APK do PC instala por cima do atual no celular (mesma chave). Testar num aparelho, com o dono.

## Também muda no plano (achado de 01/12)
- **Site (passo 4):** NÃO precisa de projeto novo na Cloudflare. A documentação diz que um projeto ligado ao Git aceita
  `wrangler pages deploy` feito à mão, e que dá para desligar as publicações automáticas.
  Os domínios lafouch.com e www.lafouch.com ficam onde estão, e não há troca de domínio.
- **App (passo 3):** `firebase deploy --only hosting --dry-run` passou neste PC (lafouch-2f6bd). A publicação de verdade é da APP,
  com o selo, depois do conserto do app.js atrasado (recado de 01/12).
