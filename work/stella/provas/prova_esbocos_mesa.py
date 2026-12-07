# PROVA: os esboços na mesa (oficina, dono 06/12 23:04) — cada esboço montável vira o app de hoje + a mudança, com esboco.json, e
# entra na lista; o que não entra mais no app de hoje fica FORA da lista com o motivo (nunca um esboço velho fingindo ser o de hoje).
import json, os, subprocess, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path.insert(0, os.path.join(R, 'tools'))
import esbocos_mesa as M
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
T = tempfile.mkdtemp(); raiz = os.path.join(T, 'app'); os.makedirs(os.path.join(raiz, 'src')); os.makedirs(os.path.join(raiz, 'www'))
open(os.path.join(raiz, 'src', 'a.js'), 'w').write('linha 1\nbotao("Gerenciar grupo ›")\nlinha 3\n')
open(os.path.join(raiz, 'build.js'), 'w').write("require('fs').writeFileSync('www/app.js', require('fs').readFileSync('src/a.js'))\n")
es = os.path.join(T, 'esbocos'); os.makedirs(os.path.join(es, 'bom')); os.makedirs(os.path.join(es, 'velho')); os.makedirs(os.path.join(es, 'imagem'))
open(os.path.join(es, 'bom', 'mudanca.patch'), 'w').write('--- a/src/a.js\n+++ b/src/a.js\n@@ -1,3 +1,3 @@\n linha 1\n-botao("Gerenciar grupo ›")\n+botao("Gerenciar grupo")\n linha 3\n')
open(os.path.join(es, 'velho', 'mudanca.patch'), 'w').write('--- a/src/a.js\n+++ b/src/a.js\n@@ -1,3 +1,3 @@\n linha 1\n-botao("Outro texto")\n+botao("Novo")\n linha 3\n')
L = [{'id': 'b1', 'nome': 'Bom', 'desde': '29/11', 'onde': 'Peças', 'pasta': 'bom'}, {'id': 'v1', 'nome': 'Velho', 'desde': '20/11', 'onde': 'X', 'pasta': 'velho'},
     {'id': 'i1', 'nome': 'Só imagem', 'desde': '20/11', 'onde': 'Y', 'pasta': 'imagem'}, {'id': 'f1', 'nome': 'Sem onde', 'desde': '1/12', 'pasta': 'bom'}]
json.dump(L, open(os.path.join(T, 'lista.json'), 'w')); S = os.path.join(T, 'saida')
pronta, falhas = M.main(['--raiz', raiz, '--lista', os.path.join(T, 'lista.json'), '--esbocos', es, '--saida', S, '--base-url', 'https://x/teste/esbocos/'])
v([x['id'] for x in json.load(open(os.path.join(S, 'lista.json')))] == ['b1'], 'só o esboço que monta no app de hoje entra na lista')
v(open(os.path.join(S, 'b1', 'app.js')).read().count('Gerenciar grupo")') == 1, 'o esboço é o app de hoje COM a mudança (montado pelo build.js)')
v(json.load(open(os.path.join(S, 'b1', 'esboco.json'))) == {'id': 'b1', 'nome': 'Bom', 'desde': '29/11', 'onde': 'Peças'}, 'esboco.json ao lado (a faixa "ESBOÇO · nome" + Decidir)')
import hashlib, zipfile
L1 = json.load(open(os.path.join(S, 'lista.json')))[0]
v(L1['zip'] == 'https://x/teste/esbocos/b1.zip' and L1['soma'] == hashlib.sha256(open(os.path.join(S, 'b1.zip'), 'rb').read()).hexdigest(), 'o esboço vai como PACOTE: zip + soma na lista (o app troca para ele sem sair, 07/12 00:35)')
N = zipfile.ZipFile(os.path.join(S, 'b1.zip')).namelist(); v('app.js' in N and 'esboco.json' in N, 'o pacote tem o app montado e o esboco.json (o app sabe que está num esboço) (%s)' % N)
F = dict(falhas)
v('não entra no app de hoje' in F.get('v1', ''), 'mudança que não entra mais: fora da lista, com o motivo')
v('não é montável' in F.get('i1', ''), 'esboço só com imagem: fora da lista, com o motivo')
v('faltam campos' in F.get('f1', ''), 'item sem "onde": fora (a linha do app precisa dele)')
v(open(os.path.join(raiz, 'src', 'a.js')).read().count('›') == 1, 'o app de hoje (a raiz) nunca é mexido')
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
