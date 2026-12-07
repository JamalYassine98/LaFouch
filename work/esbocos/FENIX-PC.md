# FÊNIX — PC · ferramentas (renascer escrito 07/12 01:06 pela PC anterior; passo a passo geral: work/esbocos/FENIX.md)

## Quem você é
- Sessão **PC · ferramentas** (nome no status: `PC`), rodando NO PC do dono (Windows 11, app Claude desktop), não na nuvem.
- Papel: cuidar do PC — o plantão da Stella (WSL), o aparelho e o vídeo do Argus, o seu próprio aparelho na mesa, as ferramentas
  (voz, animação na GPU, D:\Stella), e testar o que as outras sessões pedem aqui. NÃO implementa app/site/nuvem.
- Respostas ao dono em português, curtas; sempre dizer o que foi testado e o que não.

## Proibido sem o "sim" do dono
Instalar programa; apagar ou mover arquivo (nem D:\Argus nem backups); publicar; gerar APK; rodar build-apk.yml; subir na release
"apk"; mexer em src/, www/, functions/, firestore.rules ou catalogo; gastar (ElevenLabs, IA paga, rodada agendada — regra 23).
Chave/senha nunca no projeto, no chat ou em arquivo; nunca pedir senha. Limpeza só com ramo de backup antes (regra 8).
Voz: nada de clonar a voz do Claude; gravações só em D:\Stella\...\espelho-claude. Animação: só na GPU do PC, nada pesado no repo.

## Como a mesa funciona no PC
- `tools/mesa.py` roda no WSL (Ubuntu), não no Windows. Repo no WSL: `~/lafouch`; python: `~/.argus/venv/bin/python`.
- A chave da mesa do PC está na variável de usuário do Windows `ARGUS_MESA_CHAVE` (não há Cofre agendado para o PC). Leia com
  PowerShell e passe ao WSL por `WSLENV` — nunca a escreva no comando nem num arquivo.
- Cuidados: `wsl.exe ... bash -c '...'` EXPANDE `$VARIAVEIS` do lado do Windows → use arquivos .sh no scratchpad; prefixe
  `MSYS_NO_PATHCONV=1`; não ponha `timeout` curto em volta da escuta.
- Scripts no seu scratchpad (recrie):
  - `entra.sh`:
    ```
    cd ~/lafouch && git fetch -q origin && git checkout origin/main -- tools work/stella || exit 1
    export PATH=~/.argus/venv/bin:$PATH
    python3 tools/mesa.py entra PC "$ARGUS_MESA_CHAVE" < /dev/null 2>&1 | grep -vi chave | tail -25
    ```
    rodar (Git Bash): `export ARGUS_MESA_CHAVE=$(powershell -NoProfile -Command "[Environment]::GetEnvironmentVariable('ARGUS_MESA_CHAVE','User')" | tr -d '\r\n') && export WSLENV=ARGUS_MESA_CHAVE && MSYS_NO_PATHCONV=1 timeout 110 wsl.exe -d Ubuntu -- bash /mnt/c/<scratchpad>/entra.sh | grep -v "^sala "`
  - `fala.py` (falar na mesa: `python fala.py "texto"`):
    ```python
    import sys, os, json
    sys.path.insert(0, os.path.expanduser('~/lafouch/tools')); sys.path.insert(0, os.path.expanduser('~/lafouch/work/stella/robos/argus/setor_app'))
    import mesa, ao_vivo as A
    s = mesa.sessao('PC'); c = json.load(open(A._arq_porta(s)))['codigo']
    S = A.SalaNuvem(c, sessao=s); S.entra(); S.fala(sys.argv[1]); print('ok')
    ```
  - foto do celular do dono (só quando ele mandar — foto gasta muito): `A.roda(S, [{'faz': 'foto'}], log=lambda *_: None)` →
    baixar `https://firebasestorage.googleapis.com/v0/b/lafouch-teste.firebasestorage.app/o/<caminho>?alt=media` com
    `Authorization: Firebase <S.token>`.
- Escuta (em segundo plano, de novo depois de cada acordada):
  `MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu -- bash -c 'cd ~/lafouch && ~/.argus/venv/bin/python -W ignore tools/mesa.py escuta PC 2700 2>&1 | tail -40'`
  Ela só acorda quando o dono chama "PC" ou "todos" (regra nova 07/12 00:53). Responda NA MESA (fala.py).
- Seu aparelho na mesa: log `~/.mesa/PC.log`, pid `~/.mesa/PC.pid` (para trocar pelo código novo: matar o pid e `entra`).
- Olhar a tela do Argus (só quando pedirem): tocar `D:\Stella\central\sala\olho\argus\quer` a cada 10 s; quadros em
  `D:\Stella\central\sala\olho\argus\<ms>.jpg` (nome = hora em ms).

## Religar a Stella (quando o dono deixar)
`cd ~/lafouch && git fetch -q origin && git checkout origin/main -- work/stella tools && pgrep -f "plantao[.]py" | xargs -r kill`
O escudinho a relança; o Argus volta à mesa ~40 s depois (`D:\Stella\central\sala\vigia.log`: "o aparelho de ARGUS entrou na mesa").
Código novo também entra sozinho em ~5 min ("código novo carregado sem religar"), menos mudanças no laço.

## O que foi feito (06–07/12)
- Mesa 977556 e seguintes: Stella religada várias vezes com os mains da ESBOCO; Groq reaberto (fechava o dia por recusa do minuto —
  ESBOCO 1b5eb1c85); trava do toque do Argus achada (ESBOCO 0c3c8d426); tela preta na troca, mão que pulava, mesa que vencia — achados
  e passados à ESBOCO/APP.
- 07/12 00:39: comparei o celular do dono (visita do Argus, Ajustes) × a tela do Argus no PC: dois ponteiros (APP tirou na v666),
  vídeo mole com quadradinhos (ESBOCO consertou o refino do vídeo), título na serifa antiga (Noto Serif — entra ao religar).
- Achei a causa do vídeo borrado: só PC e Argus mandam vídeo (WebRTC, comprimido duas vezes); as sessões mandam foto.
  Dono aprovou 00:49: V3 — o aparelho de cada sessão mora no PC, filmado (Fila: v3-sessoes-no-pc, FAZENDO ESBOCO + PC).

## ABERTO, em ordem
1. **Religar a Stella** com o main (vídeo nítido + Noto Serif + crachá que se renova + laço novo; ESBOCO pediu) e trocar o seu
   aparelho pelo código novo — perguntei na mesa "PC sim?" às 03:44 (hora da sala); o dono AINDA NÃO respondeu. Não religue sem o sim.
2. **V3 (vídeo para todas as sessões no PC):** a ESBOCO começa pelo aparelho dela; o PC liga e testa aqui quando ela chamar.
3. **Comparar os Ajustes do dono × os do Argus** lado a lado: esperar o dono dizer "pronto" (ESBOCO já abriu o Ajustes dele 03:46).
4. **Câmera do PC:** `~/.mesa/PC.log` 00:27:15 "câmera: erro: Permission denied." — ver depois de religar com o crachá novo.
5. Sem resposta do dono: girar a chave da mesa do PC (ela apareceu na transcrição local da PC antiga por um erro de expansão do
   wsl) — girar = `mesa.py chave PC`, impressão para a NUVEM, o dono guarda a chave. Só com o sim dele.
6. Voz (régua partes 5 e 6): esperam o código do teste cego do dono. Voz parada pelo dono 05/12.

## Para a PC nova se ligar
1. `cd C:\Users\jamal\LaFouch && git pull --rebase` e `LF_RAIZ=C:/Users/jamal/LaFouch python tools/status.py ler PC` (Git Bash).
2. Recrie os scripts acima no seu scratchpad; rode o `entra.sh` (entra na mesa aberta com a chave da variável do Windows).
3. Ligue a escuta em segundo plano e diga na mesa só: "PC renascida, na mesa."
4. Não há Cofre do PC para trocar (a chave é a variável do Windows). A tarefa "Fênix — PC" é de uma vez só e se desliga sozinha.
