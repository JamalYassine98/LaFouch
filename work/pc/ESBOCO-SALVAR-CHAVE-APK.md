# Esboço — salvar a chave do APK antes de sair do GitHub (PC · ferramentas, 30/11/2026)

Decisão do dono (30/11): caminho **B** — salvar a chave atual (não fazer chave nova).
Motivo: o dono não tem a frase `APK_CHAVE`; o GitHub nunca mostra um segredo de volta.
Nada implementado: só esboço, esperando o "implementar".

## Ideia
Um robô de uso único abre o `chave.enc` (release "apk") com a frase antiga (`APK_CHAVE`, que só o GitHub tem)
e o tranca de novo com uma frase NOVA que o dono cria e guarda (`APK_CHAVE_NOVA`).
Sai um arquivo `chave-nova.enc` para o dono baixar. A chave aberta nunca sai da máquina do robô
e nenhuma frase aparece no registro.

## Passos
1. **Dono:** cria uma frase longa (5 palavras ou mais), guarda no gerenciador de senhas e cria o segredo
   `APK_CHAVE_NOVA` no GitHub (Settings › Secrets and variables › Actions › New repository secret).
2. **Eu (depois do "implementar"):** ponho o arquivo abaixo em `.github/workflows/salvar-chave-apk.yml`, faço commit e envio.
3. **Dono:** roda o robô uma vez (Actions › "salvar a chave do APK" › Run workflow).
   Ou eu rodo, se o gh for instalado (não está neste PC).
4. **Dono:** baixa o `chave-nova.enc` (a caixa "chave-nova" no fim da execução) e guarda em
   `C:\Users\jamal\LaFouch-chaves\`, FORA do projeto (regra 22).
5. **Eu, para conferir sem ver a chave:** abro o arquivo neste PC numa pasta temporária. O openssl pede a frase e
   VOCÊ digita, sem ela ir para nenhum comando. Comparo a impressão digital (SHA-1) com a que o robô mostrou e
   com a cadastrada no Firebase, e apago a cópia aberta.
   O arquivo guardado continua sempre trancado; o roteiro dos APKs (passo 5 do plano) pede a frase só na hora de montar.
6. **No fim da saída do GitHub:** o robô vai para work/obsoletos/ e o dono apaga os segredos `APK_CHAVE` e `APK_CHAVE_NOVA`.

## Cuidados
- O repositório é PÚBLICO: o arquivo de saída do robô pode ser baixado por quem tiver conta no GitHub.
  É o mesmo risco do `chave.enc` que já está na release hoje. Fica trancado com AES-256 e 600 mil voltas, por isso a frase
  precisa ser longa. A caixa se apaga sozinha em 1 dia.
- O robô PARA (sem gerar nada) se faltar um dos segredos, se as duas frases forem iguais, se a frase antiga não abrir,
  ou se a chave nova não abrir de volta igualzinha.
- Não muda nada no app, no site nem na nuvem.

## O arquivo (.github/workflows/salvar-chave-apk.yml)
```yaml
name: salvar a chave do APK (uso único)
on: workflow_dispatch
permissions:
  contents: read
jobs:
  salvar:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - name: Trancar a chave com a frase nova
        env:
          GH_TOKEN: ${{ github.token }}
          VELHA: ${{ secrets.APK_CHAVE }}
          NOVA: ${{ secrets.APK_CHAVE_NOVA }}
        run: |
          set -euo pipefail
          [ -n "$VELHA" ] || { echo "::error::falta o segredo APK_CHAVE"; exit 1; }
          [ -n "$NOVA" ]  || { echo "::error::falta o segredo APK_CHAVE_NOVA"; exit 1; }
          [ "$VELHA" != "$NOVA" ] || { echo "::error::a frase nova é igual à antiga"; exit 1; }
          cd "$RUNNER_TEMP"; umask 077
          gh release download apk -p chave.enc -O chave.enc -R "$GITHUB_REPOSITORY"
          openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -pass env:VELHA -in chave.enc -out aberta.p12 \
            || { echo "::error::a frase antiga não abriu a chave"; exit 1; }
          keytool -list -v -keystore aberta.p12 -storepass android | grep -E 'Alias|SHA1|SHA256'
          openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -salt -pass env:NOVA -in aberta.p12 -out chave-nova.enc
          openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -pass env:NOVA -in chave-nova.enc -out volta.p12
          cmp aberta.p12 volta.p12 || { echo "::error::a chave nova não abriu igual"; exit 1; }
          shred -u aberta.p12 volta.p12
          mkdir saida; mv chave-nova.enc saida/
      - uses: actions/upload-artifact@v4
        with:
          name: chave-nova
          path: ${{ runner.temp }}/saida/chave-nova.enc
          retention-days: 1
```
(A senha `android` é a senha padrão da chave de depuração, igual ao build-apk.yml de hoje, e não é segredo.
O que protege a chave é a frase.)
