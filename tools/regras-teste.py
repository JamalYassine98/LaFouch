#!/usr/bin/env python3
"""Monta as regras do projeto de TESTE (lafouch-teste) a partir das regras REAIS (dono 28/11/2026, Fase 3).

Um lugar só: quem edita, edita o firestore.rules (o da loja). Daqui saem:
  firestore.teste.rules = firestore.rules, com o UID do dono do projeto de teste, + SÓ os blocos do teste
                          (relatórios do LaFouch Teste e o Argus AO VIVO da Sala, 03/12);
  storage.teste.rules   = tudo fechado, menos a foto da tela do relatório (só criar) e as fotos do aviso do Argus ao vivo.
Nunca editar os .teste.rules à mão: o teste functions/teste-regras-teste.js falha se eles não forem o que este script monta.

Uso:  python3 tools/regras-teste.py           (grava os dois arquivos)
      python3 tools/regras-teste.py --conferir (só confere; sai com erro se estiverem diferentes)
"""
import os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UID_REAL = 'jJzNDoMHtuRNOAF1GhJfNYDMlE63'   # functions/index.js DONO_UID (projeto lafouch-2f6bd)
UID_TESTE = 'uvYpqxPJZjTsSE9SACouW0nZH4d2'  # functions/index.js DONO_UID (projeto lafouch-teste)

CABECA = ("// GERADO por tools/regras-teste.py a partir do firestore.rules — NÃO EDITAR À MÃO.\n"
          "// Projeto lafouch-teste: as MESMAS regras da loja, com o dono do teste, + só as áreas do teste (relatórios e Argus ao vivo).\n")

# Relatório de erro do app "LaFouch Teste": o app (login anônimo) só CRIA; ninguém lê, muda ou apaga pelo celular.
# As sessões leem com a conta só-leitura (tools/relatorios). No máximo 20 por aparelho por hora: o nome do documento é
# <uid>_<hora>_<n>, com a hora de agora e n de 0 a 19, e criar um nome que já existe é negado.
RELATORIOS = """    // TESTE (28/11/2026): relatório de erro do app "LaFouch Teste" — só criar; leitura só pelas sessões (conta só-leitura)
    match /relatorios/{id} {
      allow create: if request.auth != null
        && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && id.matches('^' + request.auth.uid + '_' + string(math.floor(request.time.toMillis() / 3600000)) + '_(1?[0-9])$')
        && request.resource.data.keys().hasOnly(['canal', 'v', 'tela', 'acao', 'erro', 'pilha', 'aparelho', 'ts', 'foto'])
        && request.resource.data.keys().hasAll(['canal', 'v', 'tela', 'erro', 'ts'])
        && request.resource.data.canal == 'teste'
        && request.resource.data.v is string && request.resource.data.v.size() <= 20
        && request.resource.data.tela is string && request.resource.data.tela.size() <= 60
        && request.resource.data.get('acao', '') is string && request.resource.data.get('acao', '').size() <= 80
        && request.resource.data.erro is string && request.resource.data.erro.size() <= 500
        && request.resource.data.get('pilha', '') is string && request.resource.data.get('pilha', '').size() <= 4000
        && request.resource.data.get('aparelho', '') is string && request.resource.data.get('aparelho', '').size() <= 120
        && request.resource.data.ts == request.time
        && request.resource.data.get('foto', false) is bool;
    }
"""

# Argus AO VIVO na Sala do celular (03/12, parte 2 da Sala; ESBOCO): a porta do Argus escreve o estado da rodada a cada passo,
# num documento por frente (app | site | cam), sempre substituído; só o dono lê. Quem escreve: o crachá do Argus (stellaPasse:
# PC ou nuvem), sem chave no projeto (regra 22). O formato é o S.argusRodada que o app espera.
ARGUS_VIVO = """    // TESTE (03/12/2026): Argus AO VIVO da Sala — só o crachá do Argus escreve; só o dono lê
    match /stellaArgus/{que} {
      allow read: if dono();
      allow create, update: if cracha() && request.auth.token.robo == 'argus' && que in ['app', 'site', 'cam']
        && request.resource.data.keys().hasOnly(['que', 'rodada', 'feitas', 'total', 'toques', 'avisos', 'seg', 'olhos', 'aviso', 'selo', 'quando', 'onde'])
        && request.resource.data.keys().hasAll(['que', 'rodada', 'feitas', 'total', 'olhos', 'quando', 'onde'])
        && request.resource.data.que == que && request.resource.data.onde == request.auth.token.onde
        && request.resource.data.rodada is string && request.resource.data.rodada.size() <= 40
        && request.resource.data.feitas is int && request.resource.data.total is int
        && request.resource.data.get('toques', 0) is int && request.resource.data.get('avisos', 0) is int && request.resource.data.get('seg', 0) is int
        && request.resource.data.olhos is list && request.resource.data.olhos.size() <= 30
        && (request.resource.data.get('aviso', null) == null
            || (request.resource.data.aviso is map && request.resource.data.aviso.keys().hasOnly(['olho', 'tela', 'texto', 'fotos', 'zona'])
                && request.resource.data.aviso.get('texto', '') is string && request.resource.data.aviso.get('texto', '').size() <= 500))
        && (request.resource.data.get('selo', null) == null || request.resource.data.selo is map)
        && request.resource.data.quando == request.time;
    }
"""

STORAGE = """rules_version = '2';
// GERADO por tools/regras-teste.py — NÃO EDITAR À MÃO. Projeto lafouch-teste: tudo fechado, menos a foto da tela do
// relatório (o app de teste só CRIA; ninguém lê pelo celular; até 400 KB, só JPEG; mesmo nome do relatório) e as fotos do aviso
// do Argus ao vivo (03/12: o crachá do Argus grava, sempre o mesmo nome por olho — não acumula; só o dono do teste lê).
service firebase.storage {
  match /b/{bucket}/o {
    match /relatorios/{uid}/{arq} {
      allow create: if request.auth != null
        && request.auth.uid == uid
        && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && arq.matches('^' + uid + '_[0-9]{6,7}_(1?[0-9])[.]jpg$')
        && request.resource.size < 400 * 1024
        && request.resource.contentType == 'image/jpeg';
    }
    match /stellaArgus/{que}/{arq} {
      allow read: if request.auth != null && request.auth.uid == '""" + UID_TESTE + """';
      allow write: if request.auth != null && request.auth.token.get('robo', '') == 'argus'
        && request.auth.token.get('onde', '') in ['pc', 'nuvem']
        && request.auth.token.get('ate', 0) > request.time.toMillis()
        && que in ['app', 'site', 'cam']
        && arq.matches('^[0-9]{1,2}-(agora|aprovado)[.]jpg$')
        && request.resource != null
        && request.resource.size < 400 * 1024
        && request.resource.contentType == 'image/jpeg';
    }
  }
}
"""


def monta():
    real = open(os.path.join(RAIZ, 'firestore.rules'), encoding='utf-8').read()
    if real.count(UID_REAL) != 1:
        raise SystemExit('firestore.rules: o UID do dono real precisa aparecer exatamente 1 vez (achei %d)' % real.count(UID_REAL))
    corpo = real.replace(UID_REAL, UID_TESTE)
    linhas = corpo.rstrip().split('\n')
    # o arquivo real termina com "  }" (fecha documents) e "}" (fecha o service): o bloco entra antes desses dois fechos
    if linhas[-1].strip() != '}' or linhas[-2].strip() != '}':
        raise SystemExit('firestore.rules: fim inesperado (esperava "  }" e "}")')
    corte = '\n'.join(linhas[:-2]) + '\n'
    return CABECA + corte + RELATORIOS + ARGUS_VIVO + '  }\n}\n', STORAGE


def main():
    fs_teste, st_teste = monta()
    alvos = {'firestore.teste.rules': fs_teste, 'storage.teste.rules': st_teste}
    if '--conferir' in sys.argv:
        ruins = [n for n, t in alvos.items() if not os.path.exists(os.path.join(RAIZ, n)) or open(os.path.join(RAIZ, n), encoding='utf-8').read() != t]
        if ruins:
            raise SystemExit('regras de teste desatualizadas: ' + ', '.join(ruins) + ' — rode python3 tools/regras-teste.py')
        print('regras de teste: iguais às reais + relatórios + Argus ao vivo')
        return
    for n, t in alvos.items():
        open(os.path.join(RAIZ, n), 'w', encoding='utf-8').write(t)
    print('gravado: ' + ', '.join(alvos))


if __name__ == '__main__':
    main()
