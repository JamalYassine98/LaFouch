#!/usr/bin/env python3
"""Monta as regras do projeto de TESTE (lafouch-teste) a partir das regras REAIS (dono 28/11/2026, Fase 3).

Um lugar só: quem edita, edita o firestore.rules (o da loja). Daqui saem:
  firestore.teste.rules = firestore.rules, com o UID do dono do projeto de teste, + SÓ os blocos do teste
                          (relatórios do LaFouch Teste, o Argus AO VIVO da Sala e a SALA do teste ao vivo, 03/12);
  storage.teste.rules   = tudo fechado, menos a foto da tela do relatório (só criar) e as fotos do aviso do Argus ao vivo;
  firestore.stella.rules = a CASA DA STELLA (lafouch-stella, 08/12): SÓ o cérebro — os mesmos crachás, lições, memória e livro das
                          cotas do firestore.rules/daqui, copiados destes mesmos pedaços (nada escrito duas vezes); o resto fechado.
Nunca editar os .teste.rules à mão: o teste functions/teste-regras-teste.js falha se eles não forem o que este script monta.

Uso:  python3 tools/regras-teste.py           (grava os dois arquivos)
      python3 tools/regras-teste.py --conferir (só confere; sai com erro se estiverem diferentes)
"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, sys

RAIZ = casa.raiz()
UID_REAL = 'jJzNDoMHtuRNOAF1GhJfNYDMlE63'   # functions/index.js DONO_UID (projeto lafouch-2f6bd)
UID_TESTE = 'uvYpqxPJZjTsSE9SACouW0nZH4d2'  # functions/index.js DONO_UID (projeto lafouch-teste)

# Fila 125 (dono 04/12 01:14): as sessões que entram na sala. A LISTA EXISTE UMA VEZ (16/12): vem da casa da Stella (casa.SALA) e daqui
# sai também para as funções (functions/nomes.json, que o functions/sala.js lê) — ninguém mais a escreve à mão
SESSOES = list(casa.SALA)
OLHOS8 = list(casa.OLHOS_TODOS)   # os 8 olhos do escritório (as câmeras em vídeo, o mapa dos olhos)
NOME = '(' + '|'.join(SESSOES) + ')-[0-9]{4,9}'   # ordens/respostas/fotos: <SESSÃO>-0001 (21/12: a sala é uma só e dura — o número passa de 9999)
# a sala ESQUECIDA: quantos dias parada até o relógio a varrer — a MESMA conta do functions/sala.js (DURA; teste-sala.js confere)
DIAS_PARADA = 30
# os robôs da Stella (a mesma lista do functions/stella.js ROBOS; teste-regras-teste.js confere)
ROBOS_PRESENCA = ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus']

CABECA = ("// GERADO por tools/regras-teste.py a partir do firestore.rules — NÃO EDITAR À MÃO.\n"
          "// Projeto lafouch-teste: as MESMAS regras da loja, com o dono do teste, + só as áreas do teste (relatórios e Argus ao vivo).\n")

# Relatório de erro do app "LaFouch Teste": o app (login anônimo) só CRIA; ninguém lê, muda ou apaga pelo celular.
# As sessões leem com a conta só-leitura (tools/relatorios). No máximo 20 por aparelho por hora: o nome do documento é
# <uid>_<hora>_<n>, com a hora de agora e n de 0 a 19, e criar um nome que já existe é negado.
# (06/12: era math.floor(int/int) — nas regras int/int já é inteiro e math.floor(int) dá erro → TODO relatório era recusado;
#  agora int(...). Achado pela prova do emulador do GRAVADOR.)
# O MAPA VIVO (dono 01/01/2027 08:47: "é possível ele se atualizar sozinho ao vivo"): o app do Teste conta, num documento por aparelho, que botão leva a que tela (src/nucleo/relatorio.js,
# mapaLiga); só acrescenta ao seu, e não lê. O Argus lê, junta no mapa do app e apaga (robos/argus/setor_app/mapa_do_app.py, do_app).
MAPA_VIVO = """    // TESTE (01/01/2027): o mapa vivo do app — o aparelho só acrescenta ao próprio documento; só o Argus lê e apaga
    match /mapaVivo/{uid} {
      allow create, update: if request.auth != null && request.auth.uid == uid
        && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && request.resource.data.keys().hasOnly(['novas', 'ts']) && request.resource.data.ts == request.time
        && request.resource.data.novas is list && request.resource.data.novas.size() <= 500
        && (resource == null || request.resource.data.novas.hasAll(resource.data.novas));
      allow read, delete: if cracha() && request.auth.token.robo == 'argus';
    }
"""
RELATORIOS = """    // TESTE (28/11/2026): relatório de erro — só criar (e somar as vezes); leitura só pelas sessões (conta só-leitura).
    // GRAVADOR DE BORDO (dono 06/12 00:32): o app OFICIAL também entrega aqui (canal 'oficial', a mesma conta anônima técnica);
    // o mesmo caso na mesma hora soma 'vezes' (+1 por vez) no documento que o mesmo aparelho criou.
    match /relatorios/{id} {
      allow create: if request.auth != null
        && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && id.matches('^' + request.auth.uid + '_' + string(int(request.time.toMillis() / 3600000)) + '_(1?[0-9])$')
        && request.resource.data.keys().hasOnly(['canal', 'v', 'tipo', 'tela', 'acao', 'erro', 'pilha', 'aparelho', 'registro', 'vezes', 'ts', 'foto'])
        && request.resource.data.keys().hasAll(['canal', 'v', 'tela', 'erro', 'ts'])
        && request.resource.data.canal in ['teste', 'oficial']
        && request.resource.data.v is string && request.resource.data.v.size() <= 20
        && request.resource.data.get('tipo', 'erro') in ['erro', 'travada', 'sync']
        && request.resource.data.tela is string && request.resource.data.tela.size() <= 60
        && request.resource.data.get('acao', '') is string && request.resource.data.get('acao', '').size() <= 80
        && request.resource.data.erro is string && request.resource.data.erro.size() <= 500
        && request.resource.data.get('pilha', '') is string && request.resource.data.get('pilha', '').size() <= 4000
        && request.resource.data.get('aparelho', '') is string && request.resource.data.get('aparelho', '').size() <= 120
        && request.resource.data.get('registro', '') is string && request.resource.data.get('registro', '').size() <= 30000
        && request.resource.data.get('vezes', 1) == 1
        && request.resource.data.ts == request.time
        && request.resource.data.get('foto', false) is bool;
      // o Argus (crachá) lê os relatórios para montar os casos do gravador (dono 06/12 12:14); o celular continua sem ler
      allow get, list: if cracha() && request.auth.token.robo == 'argus';
      allow update: if request.auth != null && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && id.matches('^' + request.auth.uid + '_[0-9]+_(1?[0-9])$')
        && request.resource.data.diff(resource.data).affectedKeys().hasOnly(['vezes'])
        && request.resource.data.vezes == resource.data.get('vezes', 1) + 1;
    }
"""

# Argus AO VIVO na Sala do celular (03/12, parte 2 da Sala): a porta do Argus escreve o estado da rodada a cada passo,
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
    // AS CÂMERAS DO ESCRITÓRIO EM VÍDEO (dono 14/12 09:52 "Concordo"; o Transmissor aprovado 06/12, work/esbocos/mesa-video): só a
    // APRESENTAÇÃO WebRTC, sem a mesa — o vídeo não passa aqui. stellaVideoPede/<OLHO>: o celular do dono (quem olha a câmera) deixa a
    // OFERTA (oferta vazia com o mesmo id = saiu); stellaVideoResp/<OLHO>: o crachá do Argus (o PC que filma) responde. OLHO = os 8 do escritório.
    match /stellaVideoPede/{s} {
      allow create, update: if dono() && s in <OLHOS8>
        && request.resource.data.keys().hasOnly(['id', 'oferta', 'em']) && request.resource.data.keys().hasAll(['id', 'oferta', 'em'])
        && request.resource.data.id is string && request.resource.data.id.size() <= 40
        && request.resource.data.oferta is string && request.resource.data.oferta.size() <= 20000 && request.resource.data.em is number;
      allow get: if dono() || (cracha() && request.auth.token.robo == 'argus');
    }
    match /stellaVideoResp/{s} {
      allow create, update: if cracha() && request.auth.token.robo == 'argus' && s in <OLHOS8>
        && request.resource.data.keys().hasOnly(['id', 'resposta', 'em']) && request.resource.data.keys().hasAll(['id', 'resposta', 'em'])
        && request.resource.data.id is string && request.resource.data.id.size() <= 40
        && request.resource.data.resposta is string && request.resource.data.resposta.size() <= 20000 && request.resource.data.em is number;
      allow get: if dono();
    }
""".replace('<OLHOS8>', repr(OLHOS8))

# SALA do teste ao vivo no celular (Fila 123, aprovada 03/12 17:39; COMO-FAZER work/esbocos/teste-ao-vivo/): o app de teste
# (login anônimo, o mesmo do relatório) cria salas/<6 números> que vale 1 h; a sessão entra pela porta salaEntra, que devolve um login
# com a marca sala=<código> e ate=vence. O aparelho só a sala dele; a sessão só a da marca; ninguém lista; nada depois de vence.
# MESA (aprovada pelo dono 05/12 17:26 e 18:48; work/esbocos/mesa-compartilhada): o CRACHÁ DA EQUIPE na sincronização é o login da sala
# (daSala: código do dono, 1 h, uma geração por sessão). A equipe lê e cria movimentos, lê as cópias e só PEDE para entrar (zap-<aparelho>);
# aprovar, revogar, a base (zbase-sync) e a cópia do dia continuam só do dono. Só no projeto de teste; a loja real nunca vê isto.
MESA = """    // TESTE (05/12/2026): MESA — o crachá da equipe (login da sala) na sincronização; nunca aprova, nunca a base, nunca a cópia do dia
    function equipe() { return request.auth != null && request.auth.token.get('sala', '') != '' && daSala(request.auth.token.sala) && viva(request.auth.token.sala); }
    function zapDe(d) { return d.matches('^zap-AP[A-Z0-9]{4}$') && request.resource.data.get('ap', '') == d.split('-')[1]; }
    function zapCampos() { return request.resource.data.keys().hasOnly(['nome', 'ts', 'ap', 'st', 'cod', 'rev']); }
    match /mov/{d} {
      allow read, create: if equipe();
    }
    match /backups/{d} {
      allow read: if equipe();
      allow create: if equipe() && zapDe(d) && request.resource.data.st == 'pend' && request.resource.data.get('rev', false) == false && zapCampos();
      allow update: if equipe() && zapDe(d) && zapCampos() && (
        (request.resource.data.st == 'pend' && request.resource.data.get('rev', false) == false)        // pedir (de novo): o dono decide
        || (request.resource.data.st == 'no' && request.resource.data.get('rev', false) == true)        // cancelar o próprio pedido
        || (request.resource.data.get('st', '') == resource.data.get('st', '')
            && !request.resource.data.diff(resource.data).affectedKeys().hasAny(['rev', 'st'])));       // só dizer "estou aqui"
    }
"""
SALAS = """    // TESTE (03/12/2026): SALA do teste ao vivo (contrato do Argus 17:43) — o aparelho cria; a sessão entra pela porta salaEntra; acaba quando o dono para (esquecida: 30 dias)
    function aparelho() { return request.auth != null && request.auth.token.firebase.sign_in_provider == 'anonymous'; }
    // a sessão que entrou pela porta: a marca da sala e a GERAÇÃO atual do login daquela sessão (entrar de novo troca o velho); o crachá não tem hora: vale enquanto a sala viver — viva()
    function daSala(c) {
      return request.auth != null && request.auth.token.get('sala', '') == c
        && request.auth.token.get('sessao', '') != '' && sala(c).get('sessoes', {}).get(request.auth.token.sessao, 0) == request.auth.token.get('ger', -1);
    }
    function daSessao(n) { return n.split('-')[0] == request.auth.token.sessao; }  // ordens/respostas/fotos levam o nome da sessão na frente
    function sala(c) { return get(/databases/$(database)/documents/salas/$(c)).data; }
    // a conversa de grupo (07/12 04:16): a quem a fala do dono responde — uma sessão da lista e o 'em' daquela fala
    function respondeOk(r) { return r is map && r.keys().hasOnly(['sessao', 'em']) && r.keys().hasAll(['sessao', 'em'])
      && r.sessao is string && r.sessao.matches('^(""" + '|'.join(SESSOES) + """)$') && r.em is string && r.em.size() <= 40; }
    // MESA SEM PRAZO (dono 06/12 23:40) e SEM A HORA PARADA (dono 15/12 15:17): quem acaba a sala é o dono; o relógio só varre a ESQUECIDA,
    // """ + str(DIAS_PARADA) + """ dias depois da ÚLTIMA ATIVIDADE ('ativa', que só a nuvem grava; sem ela, 'criada') — a mesma conta de functions/sala.js
    function fim(d) { return d.get('ativa', d.criada) + duration.value(""" + str(DIAS_PARADA) + """, 'd'); }
    function viva(c) { return fim(sala(c)) > request.time; }
    function doAparelho(c) { return aparelho() && sala(c).uid == request.auth.uid; }
    function painel(d) {  // o que o app mostra na faixa: versao, passo, total, agora, difs
      return (!('versao' in d) || (d.versao is string && d.versao.size() <= 40)) && (!('passo' in d) || d.passo is int) && (!('total' in d) || d.total is int)
        && (!('agora' in d) || (d.agora is string && d.agora.size() <= 80)) && (!('difs' in d) || d.difs is int);
    }
    function argusDaCasa() { return cracha() && request.auth.token.robo == 'argus'; }   // a escuta ao vivo do PC: o corpo do Argus ouve a sala (21/12)
    match /salas/{c} {
      allow create: if c.matches('^[0-9]{6}$') && aparelho()
        && request.resource.data.keys().hasAll(['uid', 'criada', 'vence', 'estado'])
        && request.resource.data.keys().hasOnly(['uid', 'criada', 'vence', 'estado', 'versao', 'passo', 'total', 'agora', 'difs'])
        && request.resource.data.uid == request.auth.uid && request.resource.data.criada == request.time
        && request.resource.data.vence is timestamp && request.resource.data.vence > request.time
        && request.resource.data.vence <= request.time + duration.value(1, 'h') && request.resource.data.estado == 'esperando' && painel(request.resource.data);
      allow get: if fim(resource.data) > request.time && ((aparelho() && resource.data.uid == request.auth.uid) || daSala(c) || argusDaCasa());
      // o aparelho atualiza a faixa e pode parar/terminar; quem LIGA é só a porta salaEntra (servidor). FECHAR A MESA (21/12: a sala é UMA
      // só, a do corpo do Argus; a mesa aberta é só o Claudinho dentro): o aparelho pode TIRAR alguém da sala — só tirar, nunca pôr nem mudar
      allow update: if aparelho() && resource.data.uid == request.auth.uid && fim(resource.data) > request.time
        && request.resource.data.diff(resource.data).affectedKeys().hasOnly(['estado', 'versao', 'passo', 'total', 'agora', 'difs', 'sessoes'])
        && (!('sessoes' in request.resource.data.diff(resource.data).affectedKeys())
            || (request.resource.data.sessoes is map && request.resource.data.sessoes.diff(resource.data.get('sessoes', {})).addedKeys().size() == 0
                && request.resource.data.sessoes.diff(resource.data.get('sessoes', {})).changedKeys().size() == 0))
        && (request.resource.data.estado == resource.data.estado || request.resource.data.estado in ['parada', 'terminada']) && painel(request.resource.data);
      allow delete: if aparelho() && resource.data.uid == request.auth.uid;
      // ordens/<SESSÃO>-0001…: cada sessão escreve só com o próprio nome na frente; 'criada' = hora do servidor (o celular cumpre por ela)
      match /ordens/{n} {
        allow create: if n.matches('^""" + NOME + """$') && daSala(c) && daSessao(n) && viva(c) && sala(c).estado == 'ligada'
          && request.resource.data.n == int(n.split('-')[1]) && request.resource.data.criada == request.time
          && request.resource.data.faz is string && request.resource.data.faz.size() <= 20
          && request.resource.data.keys().size() <= 7 && (!('texto' in request.resource.data) || request.resource.data.texto.size() <= 500);
        // o celular lê para cumprir; as sessões da sala também LISTAM (para numerar depois da faxina, que traz pendências; 06/12 18:10)
        allow get, list: if (doAparelho(c) || daSala(c) || argusDaCasa()) && viva(c);   // e a escuta ao vivo do PC (21/12: sem ela a sala do corpo era recusada)
      }
      // mensagens (Fale com o Claude, Fila 124, aprovado 04/12 00:24): o dono escreve, o Claude pela sessão da marca; os dois leem.
      // QUEM FALA VEM DA PORTA (dono 20/12 22:41: "na mesa precisariamos reforçar a segurança então, tem que exigir o login também"): 'de: dono'
      // só com o LOGIN DO DONO — dono(), o mesmo crachá do pedido da conversa; o aparelho que abriu a sala (login anônimo) lê, mas não fala por ele
      match /mensagens/{m} {
        allow create: if viva(c) && sala(c).estado == 'ligada'
          && request.resource.data.keys().hasOnly(['de', 'texto', 'em', 'sessao', 'responde', 'foto']) && request.resource.data.keys().hasAll(['de', 'texto', 'em'])
          && (texto(request.resource.data.texto, 500) || ('foto' in request.resource.data && request.resource.data.texto == ''))
          && request.resource.data.em is string && request.resource.data.em.size() <= 40
          // a FOTO do chat (aprovado 13/12 01:42): só a do dono, no lugar das fotos da sala com o nome dono-<hora>
          && (!('foto' in request.resource.data) || (request.resource.data.de == 'dono' && request.resource.data.foto is string
              && request.resource.data.foto.matches('^salas/' + c + '/fotos/dono-[0-9]{10,16}[.]jpg$')))
          // conversa de grupo (aprovada 07/12 04:16): a fala do dono pode responder a uma sessão — responde:{sessao (da lista), em ≤ 40}
          && (!('responde' in request.resource.data) || (request.resource.data.de == 'dono' && respondeOk(request.resource.data.responde)))
          && ((dono() && request.resource.data.de == 'dono' && !('sessao' in request.resource.data))
              || (daSala(c) && request.resource.data.de == 'claude' && request.resource.data.get('sessao', '') == request.auth.token.sessao));
        allow get, list: if (doAparelho(c) || daSala(c)) && viva(c);
      }
      // respostas/<SESSÃO>-0001…: o aparelho responde com o mesmo nome da ordem; cada sessão lê só as suas
      // 'diagnostico' (Fila 144, 08/12): o pacote do gravador de bordo em texto — o mesmo teto do 'registro' de relatorios/
      match /respostas/{n} {
        allow create: if n.matches('^""" + NOME + """$') && doAparelho(c) && viva(c) && sala(c).estado == 'ligada'
          && request.resource.data.keys().hasOnly(['n', 'ok', 'erro', 'tela', 'coleta', 'foto', 'ms', 'diagnostico', 'viu'])
          && (!('viu' in request.resource.data) || (request.resource.data.viu is list && request.resource.data.viu.size() <= 40))   // 'viu' = o que aconteceu na tela do dono (01/01/2027: o filme)
          && (!('diagnostico' in request.resource.data) || (request.resource.data.diagnostico is string && request.resource.data.diagnostico.size() <= 30000))
          && request.resource.data.n == int(n.split('-')[1]) && request.resource.data.ok is bool
          && (!('coleta' in request.resource.data) || request.resource.data.coleta is map)
          && (!('foto' in request.resource.data) || request.resource.data.foto == 'salas/' + c + '/fotos/' + n + '.jpg');
        allow get: if daSala(c) && daSessao(n) && viva(c);
        // POR LÓGICA, NÃO POR TEMPO (dono 21/12 18:08–18:10: "as ordens disparadas POR LÓGICA" · "JÁ EXISTE ESSA FUNÇÃO"): a escuta ao vivo do PC
        // (presenca.mjs, com o crachá do Argus) ouve as respostas da sala — a ordem acorda quando o celular responde, sem perguntar de tempo em tempo
        allow list: if argusDaCasa() && viva(c);
      }
    }
"""

STORAGE = """rules_version = '2';
// GERADO por tools/regras-teste.py — NÃO EDITAR À MÃO. Projeto lafouch-teste: tudo fechado, menos a foto da tela do
// relatório (o app de teste só CRIA; ninguém lê pelo celular; até 400 KB, só JPEG; mesmo nome do relatório) e as fotos do aviso
// do Argus ao vivo (03/12: o crachá do Argus grava, sempre o mesmo nome por olho — não acumula; só o dono do teste lê).
service firebase.storage {
  match /b/{bucket}/o {
    // a sala no banco (a mesma conta de fim() nas regras do banco): viva = não esquecida ('ativa'; sem ela, 'criada' — DIAS_PARADA);
    // daSalaS = a sessão da marca, na geração atual, com a sala viva (o crachá não tem hora: vale enquanto a sala viver)
    function salaS(c) { return firestore.get(/databases/(default)/documents/salas/$(c)).data; }
    function vivaS(c) { return salaS(c).get('ativa', salaS(c).criada) + duration.value(""" + str(DIAS_PARADA) + """, 'd') > request.time; }
    function daSalaS(c) { return request.auth.token.get('sessao', '') != '' && salaS(c).get('sessoes', {}).get(request.auth.token.sessao, 0) == request.auth.token.get('ger', -1) && vivaS(c); }
    match /relatorios/{uid}/{arq} {
      allow create: if request.auth != null
        && request.auth.uid == uid
        && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && arq.matches('^' + uid + '_[0-9]{6,7}_(1?[0-9])[.]jpg$')
        && request.resource.size < 400 * 1024
        && request.resource.contentType == 'image/jpeg';
    }
    match /salas/{c}/fotos/{arq} {
      allow create: if request.auth != null && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && firestore.get(/databases/(default)/documents/salas/$(c)).data.uid == request.auth.uid
        && vivaS(c)
        && ((((arq.matches('^""" + NOME + """[.]jpg$') && request.resource.size < 400 * 1024) || (arq.matches('^dono-[0-9]{10,16}[.]jpg$') && request.resource.size <= 1600 * 1024))   // + a foto do chat (13/12)
             && request.resource.contentType == 'image/jpeg') || doFilme(arq));
      allow read: if request.auth != null && request.auth.token.get('sala', '') == c
        && (arq.split('-')[0] == request.auth.token.get('sessao', '') || arq.matches('^dono-([0-9]{10,16}[.]jpg|viu-[0-9]{1,2}[.](jpg|png|h264))$')) && daSalaS(c);   // a foto do dono e o FILME da tela dele: toda sessão da sala lê
      // O FILME DA TELA DO DONO (a ordem 'olhar'; 01/01/2027: cada momento com a sua foto, que o app tira de si): sempre os mesmos 100 nomes, um
      // por cima do outro — o mesmo celular dono da sala. H264 = um pedaço do filme, ao vivo; PNG = as três fotos do que deu errado, sem perda; JPEG = a tela parada, do APK que ainda não filma
      function doFilme(arq) { return (arq.matches('^dono-viu-[0-9]{1,2}[.]jpg$') && request.resource.size < 400 * 1024 && request.resource.contentType == 'image/jpeg')
        || (arq.matches('^dono-viu-[0-9]{1,2}[.]png$') && request.resource.size <= 1600 * 1024 && request.resource.contentType == 'image/png')
        || (arq.matches('^dono-viu-[0-9]{1,2}[.]h264$') && request.resource.size <= 1600 * 1024 && request.resource.contentType == 'video/h264'); }
      allow update: if doFilme(arq) && request.auth != null && request.auth.token.firebase.sign_in_provider == 'anonymous'
        && firestore.get(/databases/(default)/documents/salas/$(c)).data.uid == request.auth.uid && vivaS(c);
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
    // VOZES (Fila 124, 04/12): o áudio que o robô gerou no PC para o pedido voz_gera; só o crachá DAQUELE robô no PC grava, só o dono ouve
    match /stellaVozes/{robo}/{arq} {
      allow read: if request.auth != null && request.auth.uid == '""" + UID_TESTE + """';
      allow write: if request.auth != null && request.auth.token.get('robo', '') == robo
        && robo in ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus']
        && request.auth.token.get('onde', '') == 'pc'
        && request.auth.token.get('ate', 0) > request.time.toMillis()
        && arq.matches('^[A-Za-z0-9]{1,40}[.]mp3$')
        && request.resource != null
        && request.resource.size < 2 * 1024 * 1024
        && request.resource.contentType == 'audio/mpeg';
      // TIRAR UMA FALA ERRADA DO BANCO (dono 11/12: "remova as falas 9 e 12, elas são lixo… ver para excluir frases erradas"): só o
      // crachá DAQUELE robô no PC apaga, e só um .mp3 da pasta dele — o mesmo que pode gravar
      allow delete: if request.auth != null && request.auth.token.get('robo', '') == robo
        && robo in ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus']
        && request.auth.token.get('onde', '') == 'pc'
        && request.auth.token.get('ate', 0) > request.time.toMillis()
        && arq.matches('^[A-Za-z0-9]{1,40}[.]mp3$');
    }
    // A FOTO DO CHAT (aprovado 13/12 01:42): o app do dono sobe stellaFotos/<pedido>.jpg antes de criar o pedido de conversa (o mesmo
    // nome); só JPEG, até 1,6 MB, ou um vídeo MP4, até 60 MB (01/01/2027: ela vê e ouve vídeos); o Argus lê (a ponte baixa: ponte_stella.baixa_foto) e o dono lê a dele
    match /stellaFotos/{arq} {
      allow create: if request.auth != null && request.auth.uid == '""" + UID_TESTE + """'
        && (arq.matches('^conv[0-9]{10,24}[.]jpg$') && request.resource.size <= 1600 * 1024 && request.resource.contentType == 'image/jpeg'
          || arq.matches('^conv[0-9]{10,24}[.]mp4$') && request.resource.size <= 60 * 1024 * 1024 && request.resource.contentType == 'video/mp4');
      // A ENTREGA ÚNICA NA CONVERSA (aprovado 20/12; dono: "o sistema consegue me enviar vídeo de animações e todas as coisas [que] você
      // consegue preparar aqui?"): a ponte do PC sobe stellaFotos/r-<o pedido>.<ext> com o crachá do Argus (ponte_stella.arquivo_da_fala) — a
      // imagem (JPEG até 1,6 MB), o vídeo (MP4 até 25 MB) ou um documento da lista (até 20 MB); nunca um programa. Só CRIAR; o dono lê (abaixo)
      allow create: if request.auth != null && request.auth.token.get('robo', '') == 'argus' && request.auth.token.get('onde', '') in ['pc', 'nuvem']
        && request.auth.token.get('ate', 0) > request.time.toMillis()
        && arq.matches('^r-[a-z0-9][a-z0-9-]{3,60}[.](jpg|mp4|pdf|docx|xlsx|csv|pptx|txt|md|html|zip)$')
        && ((arq.matches('.*[.]jpg$') && request.resource.size <= 1600 * 1024 && request.resource.contentType == 'image/jpeg')
          || (arq.matches('.*[.]mp4$') && request.resource.size <= 25 * 1024 * 1024 && request.resource.contentType == 'video/mp4')
          || (arq.matches('.*[.](pdf|docx|xlsx|csv|pptx|txt|md|html|zip)$') && request.resource.size <= 20 * 1024 * 1024));
      allow read: if request.auth != null && (request.auth.uid == '""" + UID_TESTE + """'
        || (request.auth.token.get('robo', '') == 'argus' && request.auth.token.get('onde', '') in ['pc', 'nuvem'] && request.auth.token.get('ate', 0) > request.time.toMillis()));
    }
  }
}
"""


# B2 · PRESENÇA AO VIVO (aprovada 02/12 07:03 e 05/12 23:54; work/esbocos/argus-nuvem/ESBOCO.md): no Realtime Database do teste,
# presenca/<robô>/<onde> = {on, desde}. O robô liga com o crachá (stellaPasse) e deixa o "ao desconectar" marcando on:false — caiu a
# conexão, a nuvem marca na hora (sem relógio). Vale para TODOS os robôs. Lê: o dono do teste e os robôs; as funções leem como admin.
# A lista dos robôs e dos lugares é a do functions/stella.js (teste-regras-teste.js confere).
ONDES_PRESENCA = ['pc', 'nuvem']
# TRAVA DAS COTAS (aprovada pelo dono 06/12 00:12; work/esbocos/cotas/ESBOCO.md; cerebro: work/stella/base/cotas.py, TABELA): UM livro só
# na nuvem de teste — stellaCotas/<página>: <AAAA-MM-DD> (dia), <AAAA-MM> (mês), 'ciclo-AAAA-MM-DD' (o ciclo do plano do Claude, do dia em
# que renova; 08/12) ou 'estado' (o tamanho de agora). E a página 'plano' (o PLANO DO MÊS, 08/12): {plano (sem|pro|max|ultra), dia (1–31),
# teto_reserva (US$ ≥ 0)} — o dono escreve; e o crachá do ARGUS DO PC também, só com fonte 'pagina' + lido_em (REGRA A, 08/12: ele
# lê as páginas de cobrança); os outros robôs só leem.
# Só os crachás da Stella (qualquer robô, PC ou nuvem) escrevem: cada cota é um número que só cresce (incremento) — menos na página
# 'estado', que guarda o tamanho de agora —, e <cota>_fechado (sim/não) marca o degrau fechado. Ninguém apaga; o dono e os robôs leem.
# <cota>_aviso = até que aviso já se deu ao dono nesta página (80, 100): sem ele, o mesmo aviso ia de novo a cada gasto (01/01). claude_mes_usd_falta
# = quanto faltou para o que o plano traz, quando o serviço recusou (cotas.py: fecha): só encurta a conta, nunca a aumenta.
# Os nomes são os da TABELA do cotas.py (teste-regras-teste.js confere que são iguais).
CAMPOS_COTAS = ['claude_mes_usd', 'claude_reserva_usd', 'estudo_claude_usd', 'groq', 'cloudrun_vcpu_s', 'cloudrun_gib_s', 'cloudbuild_min', 'testlab_fisico_min', 'testlab_virtual_min', 'imagens_gb']
def cotas():
    cresce = '\n          && '.join("(!('%s' in d) || (d.%s is number && (p == 'estado' || d.%s >= a.get('%s', 0))))" % (c, c, c, c) for c in CAMPOS_COTAS)
    fechado = '\n          && '.join("(!('%s_fechado' in d) || d.%s_fechado is bool)" % (c, c) for c in CAMPOS_COTAS)
    aviso = '\n          && '.join("(!('%s_aviso' in d) || d.%s_aviso is number)" % (c, c) for c in CAMPOS_COTAS)
    todos = CAMPOS_COTAS + [c + x for x in ('_fechado', '_aviso') for c in CAMPOS_COTAS] + ['claude_mes_usd_falta']
    return """    // TESTE (06/12/2026): o LIVRO DAS COTAS — os crachás da Stella somam (números que só crescem; 'estado' guarda o tamanho de agora)
    // e marcam <cota>_fechado e <cota>_aviso (o aviso já dado); o dono e os robôs leem; ninguém apaga; a página 'plano' é do dono e do Argus do PC (o que ele leu nas páginas)
    function cotaOk(p, d, a) {
      return d.keys().hasOnly(%s)
          && %s
          && %s
          && %s
          && (!('claude_mes_usd_falta' in d) || (d.claude_mes_usd_falta is number && d.claude_mes_usd_falta >= 0));
    }
    // o PLANO DO MÊS (08/12): um dado só — o plano do Claude, o dia em que renova e o teto da reserva (US$ por mês)
    function planoValores(d) {
      return d.plano in ['sem', 'pro', 'max', 'ultra'] && d.dia is int && d.dia >= 1 && d.dia <= 31
          && d.teto_reserva is number && d.teto_reserva >= 0;
    }
    // o dono anota à mão: só os 3 campos
    function planoDono(d) {
      return d.keys().hasOnly(['plano', 'dia', 'teto_reserva']) && d.keys().hasAll(['plano', 'dia', 'teto_reserva']) && planoValores(d);
    }
    // REGRA A (dono 08/12): o Argus do PC LÊ as páginas (o plano e o dia no claude.ai, o saldo da conta da loja = o teto da reserva) e
    // anota com a marca de onde veio (fonte 'pagina') e quando leu (lido_em, a hora do servidor ou antes) — nenhum outro campo
    function planoPagina(d) {
      return d.keys().hasOnly(['plano', 'dia', 'teto_reserva', 'fonte', 'lido_em']) && d.keys().hasAll(['plano', 'dia', 'teto_reserva', 'fonte', 'lido_em'])
          && planoValores(d) && d.fonte == 'pagina' && d.lido_em is timestamp && d.lido_em <= request.time;
    }
    function argusPc() { return cracha() && request.auth.token.robo == 'argus' && request.auth.token.onde == 'pc'; }
    match /stellaCotas/{p} {
      allow read: if dono() || cracha();   // o robô precisa ler para perguntar se cabe antes de gastar
      allow create: if cracha() && p.matches('^([0-9]{4}-[0-9]{2}(-[0-9]{2})?|ciclo-[0-9]{4}-[0-9]{2}-[0-9]{2}|estado)$') && cotaOk(p, request.resource.data, {});
      allow update: if cracha() && p != 'plano' && cotaOk(p, request.resource.data, resource.data);
      allow create, update: if p == 'plano' && ((dono() && (planoDono(request.resource.data) || planoPagina(request.resource.data)))
                                              || (argusPc() && planoPagina(request.resource.data)));
    }
    // TESTE (06/12/2026): as PENDÊNCIAS dos robôs para a Central Stella — UM lugar só (avisos das cotas e os casos do gravador).
    // O robô do crachá cria e substitui as suas (o caso do gravador conta as vezes); 'em' é a hora do servidor; o dono lê e apaga.
    // As do LIVRO DAS COTAS (08/12: 'cota-*' e as do Titan 'titan-confere|sobra|diferenca-*') são do CÉREBRO da Stella: qualquer crachá
    // as escreve, com o robô que a TABELA do cotas.py diz (o Titan fala das finanças, o Argus das máquinas) — nunca troca o dono delas.
    function doCerebro(id) { return id.matches('^(cota|titan-(confere|sobra|diferenca))-.*'); }
    match /stellaPendencias/{id} {
      allow read, delete: if dono();
      // o robô lê as SUAS pendências (o gravador de bordo, 12/12: o Argus sabe quais casos já entregou e com que contagem — só relê o que mudou)
      allow get, list: if cracha() && resource.data.robo == request.auth.token.robo;
      allow create, update: if cracha() && id.matches('^[A-Za-z0-9_.:-]{1,80}$')
        && (doCerebro(id) ? (request.resource.data.robo in robos() && (resource == null || resource.data.robo == request.resource.data.robo))
                          : ((resource == null || resource.data.robo == request.auth.token.robo) && request.resource.data.robo == request.auth.token.robo))
        && request.resource.data.keys().hasOnly(['robo', 'titulo', 'sub', 'grave', 'em', 'vezes', 'desde', 'ultimo', 'onde', 'causa', 'quem', 'caminho', 'porque', 'aparelhos', 'ate'])
        && request.resource.data.get('ate', '') is string && request.resource.data.get('ate', '').size() <= 15
        && request.resource.data.keys().hasAll(['robo', 'titulo', 'grave', 'em'])
        && texto(request.resource.data.titulo, 80)
        && request.resource.data.grave is bool && request.resource.data.em == request.time
        && request.resource.data.get('sub', '') is string && request.resource.data.get('sub', '').size() <= 200
        && request.resource.data.get('vezes', '') is string && request.resource.data.get('vezes', '').size() <= 10
        && request.resource.data.get('desde', '') is string && request.resource.data.get('desde', '').size() <= 40
        && request.resource.data.get('ultimo', '') is string && request.resource.data.get('ultimo', '').size() <= 40
        && request.resource.data.get('onde', '') is string && request.resource.data.get('onde', '').size() <= 120
        && request.resource.data.get('causa', '') is string && request.resource.data.get('causa', '').size() <= 500
        // o caso do gravador (12/12): o que o Argus leu do registro e o app mostra na tela do caso (robos/argus/fiscal/erros_do_app.py pendencia)
        && request.resource.data.get('caminho', '') is string && request.resource.data.get('caminho', '').size() <= 200
        && request.resource.data.get('porque', '') is string && request.resource.data.get('porque', '').size() <= 400
        && request.resource.data.get('aparelhos', '') is string && request.resource.data.get('aparelhos', '').size() <= 200
        && request.resource.data.get('quem', '') in %s;
    }
""" % (repr(todos).replace('"', "'"), cresce, fechado, aviso, repr([''] + SESSOES))


def livro():   # só o LIVRO DAS COTAS (sem as pendências, que o app lê no teste até o passo 5 da casa)
    return cotas().split('    // TESTE (06/12/2026): as PENDÊNCIAS')[0]


def pedaco(real, comeco, fim):   # o trecho do firestore.rules de `comeco` (inclusive) até `fim` (exclusive) — um lugar só
    i = real.find(comeco); j = real.find(fim, i + 1)
    if i < 0 or j < 0: raise SystemExit('firestore.rules: não achei o pedaço "%s" … "%s"' % (comeco, fim))
    return real[real.rfind('\n', 0, i) + 1:real.rfind('\n', 0, j) + 1]


CABECA_CASA = ("// GERADO por tools/regras-teste.py a partir do firestore.rules — NÃO EDITAR À MÃO.\n"
               "// Projeto lafouch-stella (a CASA DA STELLA, 08/12): só o cérebro (lições, memória, livro das cotas), com os crachás da Stella.\n"
               "// O dono ainda não tem login na casa (o app abre a casa no passo 5): dono() = ninguém; ele vê pelo console. O resto fica fechado.\n")


# A PORTA DO OFICIAL (passo 4 da casa, 08/12): o PEDIDO de mudança na loja (stellaMudancas/<id>) — o robô do crachá cria só a mudança
# (muda) e como desfazer (antes), com os MESMOS campos, num documento de uma coleção permitida; ninguém muda nem apaga (o sim da digital
# é preso à impressão do pedido inteiro). Quem aplica é a stellaAplica do OFICIAL (functions/aplica.js; a mesma lista COLECOES, o
# teste-aplica.js confere).
COLECOES_LOJA = ['produtos']
def mudancas():
    return """    // A PORTA DO OFICIAL (08/12): o pedido de mudança na loja — só a mudança e como desfazer; ninguém muda nem apaga; quem aplica é a
    // stellaAplica do OFICIAL, só com o sim da digital do dono
    match /stellaMudancas/{id} {
      allow read: if dono() || cracha();
      allow create: if cracha() && id.matches('^[A-Za-z0-9_-]{1,80}$')
        && request.resource.data.keys().hasOnly(['caminho', 'muda', 'antes', 'por', 'porque', 'criado'])
        && request.resource.data.keys().hasAll(['caminho', 'muda', 'antes', 'por', 'criado'])
        && request.resource.data.caminho is string && request.resource.data.caminho.matches('^(%s)/[A-Za-z0-9_-]{1,120}$')
        && request.resource.data.muda is map && request.resource.data.antes is map
        && request.resource.data.muda.size() >= 1 && request.resource.data.muda.size() <= 20
        && request.resource.data.muda.keys().hasOnly(request.resource.data.antes.keys())
        && request.resource.data.antes.keys().hasOnly(request.resource.data.muda.keys())
        && request.resource.data.por == request.auth.token.robo && request.resource.data.criado == request.time
        && request.resource.data.get('porque', '') is string && request.resource.data.get('porque', '').size() <= 500;
    }
""" % '|'.join(COLECOES_LOJA)


def casa_regras(real):
    cracha = pedaco(real, 'function robos()', 'function sessao()')
    cerebro = pedaco(real, '// O CÉREBRO DA STELLA', '// máquinas (fatia 2)')
    return (CABECA_CASA + "rules_version = '2';\nservice cloud.firestore {\n  match /databases/{database}/documents {\n"
            "    function dono() { return false; }\n" + cracha + cerebro + livro() + mudancas() + '  }\n}\n')




DO_PC = "auth != null && auth.token.robo != null && auth.token.onde === 'pc' && auth.token.ate > now"   # quem escreve é o robô com o crachá do PC
N2 = '$i.matches(/^[0-9]{1,2}$/)'                                                                       # uma lista de até 100 linhas
NOTA = {'.validate': 'newData.isNumber() && newData.val() >= 0 && newData.val() <= 100'}
def TX(n): return {'.validate': 'newData.isString() && newData.val().length <= %d' % n}
AULA_REGRAS = {'$j': {'.validate': N2.replace('$i', '$j'), 'c': TX(80), 't': TX(80), 'x': TX(3000), '$outro': {'.validate': False}}}   # o que a aula ensina: os capítulos e as regras
AULA_PROVA = {'$j': {'.validate': N2.replace('$i', '$j') + ' && newData.isString() && newData.val().length <= 200'}}


def presenca():
    return json.dumps({'rules': {
        '.read': False, '.write': False,
        'presenca': {
            '.read': "auth != null && (auth.uid === '" + UID_TESTE + "' || (auth.token.robo != null && auth.token.ate > now))",
            '$robo': {'$onde': {
                '.write': 'auth != null && auth.token.robo === $robo && auth.token.onde === $onde && auth.token.ate > now',
                '.validate': '$robo.matches(/^(' + '|'.join(ROBOS_PRESENCA) + ')$/) && $onde.matches(/^(' + '|'.join(ONDES_PRESENCA) + ')$/)'
                             " && newData.hasChildren(['on', 'desde']) && newData.child('on').isBoolean()"
                             " && newData.child('desde').isNumber() && newData.child('desde').val() <= now"
                             # o corpo da NUVEM renova 'visto' (12/12 19:12): a marca vale viva, não para sempre (o PC tem o "ao desconectar")
                             " && (!newData.hasChild('visto') || (newData.child('visto').isNumber() && newData.child('visto').val() <= now))",
                'on': {}, 'desde': {}, 'visto': {},
                '$outro': {'.validate': False},
            }},
        },
        # O SINAL DA CONVERSA (dono 15/12 18:01: "Pq cada tanto tempo e não somente quando recebe a mensagem?"): conversas/<robô> = a hora
        # em que uma conversa dele mudou pela última vez (pegou, o passo, escrevendo, respondeu). Quem atende (o robô, no PC ou na nuvem)
        # grava; o app do dono ESCUTA e só então lê o pedido — sem relógio. Um número só por robô, sempre trocado: nada cresce.
        'conversas': {
            '.read': "auth != null && auth.uid === '" + UID_TESTE + "'",
            '$robo': {
                '.write': "auth != null && auth.token.robo === $robo && auth.token.onde.matches(/^(" + '|'.join(ONDES_PRESENCA) + ")$/) && auth.token.ate > now",
                '.validate': '$robo.matches(/^(' + '|'.join(ROBOS_PRESENCA) + ')$/) && newData.isNumber() && newData.val() <= now',
            },
        },
        # O AVISO DO MAIN (dono 21/12 18:59 "Tire tudo. Precisa ser por lógica"): avisos/main = a hora do último envio ao main. Quem grava
        # é o GitHub (.github/workflows/aviso-main.yml, com a conta do teste sem chave — ela passa por cima das regras); o PC escuta
        # (presenca.mjs) e só então busca o código novo e os pedidos do Claudinho — no lugar de perguntar de 30 s em 30 s e de minuto em minuto.
        'avisos': {
            '.read': "auth != null && auth.token.robo != null && auth.token.ate > now",
            'main': {'.validate': 'newData.isNumber() && newData.val() <= now'},
        },
        # A AULA AO VIVO (dono 16/12 18:38–18:54; work/esbocos/mapa-unico/stella-estudando/tela/DADOS-AO-VIVO.md): escola/agora = o passo de
        # agora da aula da Stella (work/stella/escola/aula_ao_vivo.py: a pergunta chegou · a resposta corrigida · o fim). Grava o robô com o crachá
        # do PC (a aula roda no PC); o app do dono ESCUTA na Central Stella — sem relógio. Um lugar só, sempre trocado: nada cresce.
        'escola': {
            '.read': "auth != null && auth.uid === '" + UID_TESTE + "'",
            'agora': {
                '.write': "auth != null && auth.token.robo != null && auth.token.onde === 'pc' && auth.token.ate > now",
                '.validate': "newData.hasChildren(['aula', 'materia', 'total', 'feitas', 'fase', 'em'])"   # (17/12: o que ela faz agora — `faz`; o passo sem pergunta — 'passo'; sem acerto por passo no treino e na prova — 'certas' só quando há)
                             " && newData.child('fase').val().matches(/^(pergunta|resposta|passo|fim)$/)"
                             " && newData.child('total').isNumber() && newData.child('feitas').isNumber() && (!newData.child('certas').exists() || newData.child('certas').isNumber())"
                             " && newData.child('em').isNumber() && newData.child('em').val() <= now",
                **{k: {'.validate': 'newData.isString() && newData.val().length <= 400'} for k in ('aula', 'materia', 'cad', 'fase', 'nome', 'p', 'f', 'e', 'r', 'fez', 'g')},   # os textos da pergunta e do caderno (22/12: a Central nova; aula_ao_vivo.TETO)
                'de': {'.validate': 'newData.isString() && newData.val().matches(/^(dono|cliente)$/)'},
                **{k: {'.validate': 'newData.isNumber() && newData.val() >= 0'} for k in ('s', 'rodada', 'antes')},
                'faz': {'.validate': 'newData.isString() && newData.val().matches(/^[a-z]{1,20}$/)'},
                **{k: {} for k in ('total', 'feitas', 'certas', 'em')},
                'c': {'.validate': 'newData.isBoolean()'},
                '$outro': {'.validate': False},
            },
            # OS CONTROLES DA STELLA (dono 19/12): o que o PC conta da máquina (central/ponte_stella.conta_controles) — o estudo da folha (o botão da
            # Biblioteca) e se as vozes são geradas (a janela dos Controles). Um lugar só, sempre trocado.
            'controles': {
                '.write': "auth != null && auth.token.robo != null && auth.token.onde === 'pc' && auth.token.ate > now",
                '.validate': "newData.hasChildren(['estudo', 'voz'])",
                'estudo': {'.validate': 'newData.isString() && newData.val().matches(/^(parado|estudando|pausado)$/)'},
                'voz': {'.validate': 'newData.isBoolean()'},
                '$outro': {'.validate': False},
            },
            # O BOLETIM (17/12 17:44; todas as matérias, com o dia e as aulas: a Central nova, aprovada 22/12 00:41), O CADERNO do tempo livre e O
            # MATERIAL para o dono ler: contados pela escola quando o arquivo de cada um muda (central_stella.conta_a_escola)
            'boletim': {
                '.write': DO_PC,
                '$i': {
                    '.validate': N2 + " && newData.hasChildren(['n'])",
                    'n': TX(40), 'v': NOTA, 'd': TX(5), 
                    'aulas': {'$j': {'.validate': N2.replace('$i', '$j') + " && newData.hasChildren(['n', 'v', 'd'])", 'n': TX(60), 'v': NOTA, 'd': TX(5), '$outro': {'.validate': False}}},
                    '$outro': {'.validate': False},
                },
            },
            'caderno': {
                '.write': DO_PC,
                'fora': TX(120),
                'indice': {'$i': {'.validate': "$i.matches(/^[0-9]{1,3}$/) && newData.hasChildren(['id', 't', 'd', 'n'])", 'id': {'.validate': 'newData.isString() && newData.val().matches(/^[lpb]-[0-9]{14}$/)'}, 'c': TX(40), 't': TX(80), 'd': TX(40),
                                  'n': {'.validate': 'newData.isNumber() && newData.val() > 0'}, '$outro': {'.validate': False}}},
                '$outro': {'.validate': False},
            },
            # as páginas de cada parte do caderno (o índice diz quais são): o app busca só a que o dono abre
            'paginas': {
                '$id': {
                    '.write': DO_PC, '.validate': '$id.matches(/^[lpb]-[0-9]{14}$/) || $id.matches(/^aula-[a-z0-9-]{4,120}$/)',   # aula-… = o texto de uma aula da folha (24/12), buscado quando o dono a abre
                    '$i': {'.validate': "$i.matches(/^[0-9]{1,3}$/) && (newData.hasChildren(['faz', 'h']) || newData.hasChildren(['regras']))", 'diz': TX(400), 'regras': AULA_REGRAS, 'prova': AULA_PROVA, 'faz': {'.validate': 'newData.isString() && newData.val().matches(/^[a-z]{1,20}$/)'}, 'h': TX(5),
                           **{k: TX(400) for k in ('quero', 'porque', 'lapis', 'tinta', 'p', 'f', 'e', 'r', 'fez', 'g')}, 'livro': TX(1000),   # livro = a página de um livro que ela lê (30/12): impressa, cabe mais do que a escrita à mão
                           'de': {'.validate': 'newData.isString() && newData.val().matches(/^(dono|cliente)$/)'},
                           'c': {'.validate': 'newData.isBoolean()'}, 's': {'.validate': 'newData.isNumber() && newData.val() >= 0'},
                           '$outro': {'.validate': False}},
                },
            },
            # o material de estudo (24/12 17:12: a folha inteira): a lista das aulas que esperam e quantas conversas, cada uma com o caderno em que fica; e as
            # estantes da biblioteca (24/12 23:56), com os cadernos na ordem
            'material': {
                '.write': DO_PC,
                'aulas': {'$i': {
                    '.validate': "$i.matches(/^[0-9]{1,4}$/) && newData.hasChildren(['id', 't', 'm', 'estado', 'de', 'n'])",   # até 9.999 (24/12: eram 99, e com 157 na folha a nuvem recusava a lista inteira)
                    'id': {'.validate': 'newData.isString() && newData.val().matches(/^[a-z0-9][a-z0-9-]{3,115}$/)'}, 't': TX(80), 'm': TX(40), 'c': TX(40),
                    'estado': {'.validate': 'newData.isString() && newData.val().matches(/^(ler|folha)$/)'}, 'de': {'.validate': 'newData.isString() && newData.val().matches(/^(stella|professor)$/)'}, 'n': {'.validate': 'newData.isNumber() && newData.val() >= 0'},
                    '$outro': {'.validate': False}}},
                'frases': {k: {'.validate': 'newData.isNumber() && newData.val() >= 0'} for k in ('cliente', 'dono')} | {'c': TX(40), '$outro': {'.validate': False}},
                'estantes': {'$i': {'.validate': N2 + " && newData.hasChildren(['e', 'c'])", 'e': TX(40), 'c': {'$j': {'.validate': N2.replace('$i', '$j') + ' && newData.isString() && newData.val().length <= 40'}}, '$outro': {'.validate': False}}},
                '$outro': {'.validate': False},
            },
        },
    }}, ensure_ascii=False, indent=2) + '\n'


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
    return CABECA + corte + RELATORIOS + MAPA_VIVO + ARGUS_VIVO + SALAS + MESA + cotas() + '  }\n}\n', STORAGE, casa_regras(real)


def nomes():
    """a lista da casa para as FUNÇÕES (functions/nomes.json): a porta da sala (functions/sala.js) e quem mais precisar lê deste arquivo"""
    return json.dumps({'sala': SESSOES, 'olhos': OLHOS8}, ensure_ascii=False, indent=1) + '\n'


def oficiais():
    """as regras da LOJA (firestore.rules) são escritas à mão e citam os olhos em dois pontos (quem o Argus chama à mesa; o mapa dos olhos):
    têm de ser os MESMOS da casa — senão para aqui, dizendo onde acertar"""
    import re
    real = open(os.path.join(RAIZ, 'firestore.rules'), encoding='utf-8').read()
    lista = lambda antes: set(re.findall(r"'([A-Z0-9]+)'", re.search(re.escape(antes) + r"\(\[([^\]]*)\]\)", real).group(1)))
    if lista('p.dados.chama.hasOnly') != set(SESSOES): raise SystemExit('firestore.rules: a lista de quem o Argus chama à mesa (chama.hasOnly) não é a da casa (casa.SALA)')
    if lista('m.keys().hasOnly') != set(OLHOS8) or any(('olhoOk(m.%s)' % o) not in real for o in OLHOS8):
        raise SystemExit('firestore.rules: o mapa dos olhos (olhosOk) não é o da casa (casa.OLHOS_TODOS)')


def main():
    fs_teste, st_teste, fs_casa = monta()
    alvos = {'firestore.teste.rules': fs_teste, 'storage.teste.rules': st_teste, 'database.teste.rules.json': presenca(),
             'firestore.stella.rules': fs_casa, 'functions/nomes.json': nomes()}
    oficiais()
    if '--conferir' in sys.argv:
        ruins = [n for n, t in alvos.items() if not os.path.exists(os.path.join(RAIZ, n)) or open(os.path.join(RAIZ, n), encoding='utf-8').read() != t]
        if ruins:
            raise SystemExit('regras de teste desatualizadas: ' + ', '.join(ruins) + ' — rode python3 tools/regras-teste.py')
        print('regras de teste: iguais às reais + relatórios + Argus ao vivo + salas + mesa + presença + cotas; casa da Stella: o cérebro')
        return
    for n, t in alvos.items():
        open(os.path.join(RAIZ, n), 'w', encoding='utf-8', newline='\n').write(t)   # LF também no Windows
    print('gravado: ' + ', '.join(alvos))


if __name__ == '__main__':
    main()
