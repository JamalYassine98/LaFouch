# Central da Stella · fatia 2 — os comandos do DONO para o crachá do PC (03/12/2026)

A porta `stellaPasse` já está no ar no **lafouch-teste** e recusa quem não prova quem é:
```
https://southamerica-east1-lafouch-teste.cloudfunctions.net/stellaPasse
```
Falta criar a conta de serviço `stella-pc` (SEM chave nenhuma) e deixar só o login do dono "vestir" essa conta.
Nada de chave em arquivo (regra 22). Tudo no Cloud Shell, no projeto de TESTE. A loja real não é tocada.

1. Escolher o projeto de teste:
   ```
   gcloud config set project lafouch-teste
   ```
2. Ligar o serviço que faz os tokens das contas de serviço (é grátis):
   ```
   gcloud services enable iamcredentials.googleapis.com
   ```
3. Criar a conta `stella-pc`. Ela não tem papel nenhum no projeto, só serve para provar "sou o PC":
   ```
   gcloud iam service-accounts create stella-pc --display-name="Stella - robos no PC (sem chave)"
   ```
4. Deixar só o seu login vestir a `stella-pc`. O comando usa o login que já está no Cloud Shell, então você não digita e-mail nenhum:
   ```
   gcloud iam service-accounts add-iam-policy-binding stella-pc@lafouch-teste.iam.gserviceaccount.com --member="user:$(gcloud config get-value account)" --role=roles/iam.serviceAccountTokenCreator
   ```
5. Deixar as funções do teste assinarem o crachá (o token do Firebase). Talvez já esteja feito; repetir não estraga nada:
   ```
   PN=$(gcloud projects describe lafouch-teste --format="value(projectNumber)") && gcloud iam service-accounts add-iam-policy-binding $PN-compute@developer.gserviceaccount.com --member="serviceAccount:$PN-compute@developer.gserviceaccount.com" --role=roles/iam.serviceAccountTokenCreator
   ```

Depois disso, a sessão do PC faz o `gcloud auth login` no WSL com você (uma vez) e o plantão já pede o crachá de cada robô.
Para testar sem o PC, eu provo daqui com um token falso (a porta recusa) e, com o seu "sim", com o PC de verdade.

## FEITO (03/12)
- 12:11 · o dono rodou os 5 comandos: a conta `stella-pc` existe no lafouch-teste.
- ~14:50 · a sessão do PC confirmou que **o crachá do PC funciona**, sem login novo no WSL: o gcloud do Windows já tem o login do dono, e o
  Ubuntu usa esse login pela ponte do WSL (a credencial fica só no PC). Comando, de dentro do Ubuntu (testado com argus e semp → ok, onde pc):
  `cmd.exe /c gcloud auth print-identity-token --impersonate-service-account=stella-pc@lafouch-teste.iam.gserviceaccount.com --audiences=https://southamerica-east1-lafouch-teste.cloudfunctions.net/stellaPasse --include-email`
- **Atenção:** sem `--include-email` o token não leva o e-mail, e a porta recusa (`token`).
