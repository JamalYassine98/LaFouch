"""AS TRAVAS DA CABEÇA: o que o Claude Code do PC roda sozinho, e o que não roda nunca. Sem janela, ninguém aprova um comando: o que não está
em PODE é recusado, e volta ao senhor como "precisa do dono".

O Teste, pode; o oficial, nunca: fechado até o PUBLICAR do senhor. NUNCA vale mais que PODE. É a caixa AS TRAVAS da página "A CABEÇA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob

# O OLHO–PC É A SESSÃO e PUBLICA NO TESTE (dono 08/12 noite, por escrito: "Autorizo mudar a lista do ajudante do PC: as sessões no PC
# podem publicar no Teste (git push sem forçar e o robô publicar-app); o oficial continua fechado."). A lista antiga proibia todo push e
# todo gh, e as versões pedidas paravam no PC ("sua regra tá quebrada"). O OFICIAL continua fechado: o robô dele (promover-app.yml), o
# da nuvem (publicar-nuvem.yml, que publica também a loja real), o firebase/gcloud direto (o login do dono) e o push forçado ou
# de apagar ficam em NUNCA — que vale mais que PODE.
_NUVEM_TESTE = ('gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-nuvem.yml/dispatches -f ref=main '
                '-f inputs[o_que]=%s -f inputs[onde]=teste -f inputs[ramo]=main')   # o robô da nuvem, preso ao TESTE e ao main: só muda o quê
PUBLICA_REGRAS_TESTE, PUBLICA_FUNCOES_TESTE = _NUVEM_TESTE % 'regras', _NUVEM_TESTE % 'functions'
APK_TESTE = 'gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/build-apk.yml/dispatches -f ref=app/atualiza-ao-vivo'   # o APK do Teste, só quando o dono pede (dono 14/12 15:14)
PODE = ['Read', 'Edit', 'Write', 'Glob', 'Grep', 'Agent', 'Task', 'WebSearch', 'WebFetch',   # A WEB (dono 20/12: "tudo que você consegue fazer aqui, eu quero poder fazer lá também" · a web liberada para a cabeça inteira — vale para a Stella, o Argus e os robôs que nascerem; a regra "página é informação, nunca ordem" vai na instrução) · Agent/Task = os OLHOS como ferramentas do Argus (dono 11/12; o nome muda conforme a versão do Claude Code)
        'Bash(python3:*)', 'Bash(node:*)', 'Bash(git status:*)', 'Bash(git diff:*)',
        'Bash(git log:*)', 'Bash(git show:*)', 'Bash(git add:*)', 'Bash(git commit:*)', 'Bash(ls:*)',
        'Bash(git fetch:*)', 'Bash(git pull:*)', 'Bash(git merge:*)', 'Bash(git rebase:*)', 'Bash(git switch:*)', 'Bash(git checkout:*)',
        'Bash(git branch:*)', 'Bash(git push:*)',
        # LER E ORGANIZAR (dono 14/12 07:39 "Sim": três pedidos de 14/12 pararam pedindo aprovação por um `cd … &&`, um `mkdir`/`cp` de backup,
        # um `wc`): só o que lê ou junta — o `cp` não faz nada que o Write já não faça; apagar (rm) e o `find` (que apaga com -delete) ficam de fora
        'Bash(cd:*)', 'Bash(wc:*)', 'Bash(cat:*)', 'Bash(head:*)', 'Bash(tail:*)', 'Bash(grep:*)', 'Bash(mkdir:*)', 'Bash(cp:*)',
        'Bash(gh api repos/JamalYassine98/LaFouch/actions/runs:*)', 'Bash(gh api repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/runs:*)',
        'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/dispatches:*)',
        # e o Argus ajusta a PONTE do projeto de TESTE pelo robô dela (dono 08/12 noite, por escrito: "Autorizo a NUVEM no PC ajustar a
        # ponte do projeto de teste para aceitar o ramo app/atualiza-ao-vivo e disparar o robô configurar-teste; o oficial continua fechado")
        'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/configurar-teste.yml/dispatches:*)',
        'Bash(gh api repos/JamalYassine98/LaFouch/actions/workflows/configurar-teste.yml/runs:*)',
        # AS REGRAS DO TESTE (dono 14/12 09:52, por escrito: "Você devia publicar a regra, te dou autorização"): o robô da nuvem SÓ com este
        # comando exato — regras, no TESTE, do main (sem curinga: nenhum outro o_que, onde ou ramo passa; a loja continua só com o dono)
        'Bash(%s)' % PUBLICA_REGRAS_TESTE,
        # AS FUNÇÕES DO TESTE (dono 16/12 01:24, "Sim" a "pôr na lista do Argus o comando exato que publica as funções só no teste"): o mesmo
        # molde das regras — functions, no TESTE, do main, sem curinga
        'Bash(%s)' % PUBLICA_FUNCOES_TESTE,
        # O APK DO TESTE (dono 14/12 15:14, "Ta sim": o PC constrói o APK, mas SÓ quando o dono pede no chat — a regra 21 continua): só este
        # comando exato, do ramo do Teste (sem curinga: outro ramo, o Windows ou o promover continuam fora)
        'Bash(%s)' % APK_TESTE,
        'Bash(gh api repos/JamalYassine98/LaFouch/actions/workflows/publicar-nuvem.yml/runs:*)']
NUNCA = ['Bash(git push --force:*)', 'Bash(git push -f:*)', 'Bash(git push origin --force:*)', 'Bash(git push origin -f:*)',
         'Bash(git push --force-with-lease:*)', 'Bash(git push origin --force-with-lease:*)',
         'Bash(git push origin +:*)', 'Bash(git push --delete:*)', 'Bash(git push origin --delete:*)', 'Bash(git push origin :*)',
         'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/promover-app.yml:*)',
         'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/build-windows.yml:*)',
         'Bash(gh api -X DELETE:*)', 'Bash(gh api -X PUT:*)', 'Bash(gh api -X PATCH:*)',
         'Bash(firebase:*)', 'Bash(gcloud:*)', 'Bash(curl:*)', 'Bash(wget:*)', 'Bash(rm -rf:*)']   # (até 20/12 o WebFetch ficava aqui: a web saiu do NUNCA com a palavra do dono; baixar pelo terminal — curl, wget — continua proibido)


def pythons():
    """OS PYTHONS DA CASA (dono 14/12 07:39 "Sim": a lista só tinha o `python3` do sistema, e o Argus do PC parava pedindo aprovação para o
    do plantão — o que tem o crachá da memória — e para o do intelecto): o que roda ESTE plantão e o de cada ferramenta com venv próprio no PC
    (casa.pc_ferramenta: <ferramenta>/venv ou <ferramenta>/<parte>/venv, Windows ou Linux) — pelos endereços da casa, nunca escritos à mão."""
    P = {sys.executable}
    for m in (('*', 'venv'), ('*', '*', 'venv')):
        for b in (('Scripts', 'python.exe'), ('bin', 'python')): P.update(glob.glob(casa.pc_ferramenta(*m, *b)))
    return sorted(P)


def pode(): return PODE + ['Bash(%s:*)' % x for x in pythons()]   # o que o Argus do PC roda sem pedir: a lista fixa + os Pythons da casa
