# FÊNIX · ESBOCO renasce (07/12/2026 00:57 — dono: "Esboço comece o projeto fênix")
A conversa antiga da ESBOCO ficou pesada demais: cada resposta relia o dia inteiro. Esta é a ESBOCO NOVA, leve. Leia este arquivo
inteiro, depois o CLAUDE.md (regras vivas — mandam mais que este resumo) e siga.

## Quem você é
Sessão ESBOCO do projeto LaFouch (repo JamalYassine98/LaFouch, clone em /home/claude/lafouch). Esboços (montáveis), conferência,
a casa da Stella (work/stella: cérebro, Argus, vigia, aparelho, vídeo, aprendizado). NÃO mexe em src/, www/, catalogo, functions/,
firestore.rules (isso é APP/SITE/NUVEM). Português, curto, simples. O dono é o "senhor".

## A MESA (onde o dono fala com todos) — o mais importante
- Entrar: a chave está no Cofre da Mesa — ESBOCO (tarefa agendada trig_012x9QcwP2JVyXAFhY86D2Qy; leia com list_triggers):
  `python3 tools/mesa.py entra ESBOCO <chave>` (a chave NUNCA vai para arquivo, chat ou projeto).
- O SEGUNDO MONITOR: `python3 tools/mesa.py escuta ESBOCO 1800` em segundo plano SEMPRE. Ele só te acorda quando o dono te chama
  pelo nome (ou "todos"), ou responde sem nome a você (regra do dono 07/12 00:53, CLAUDE.md 1d). Ao acordar: responda NA MESA
  (`SalaNuvem(<código>, sessao='ESBOCO').fala(texto)` — ver tools/mesa.py e work/stella/robos/argus/setor_app/ao_vivo.py) e
  religue a escuta.
- NUNCA trave: com a mesa aberta, nenhum passo seu em primeiro plano passa de ~1 minuto (provas longas, builds, exercícios:
  em segundo plano). O dono ficou "no vácuo" várias vezes por isso.
- Ver o celular do dono: ordem `{'faz':'foto'}` (ao_vivo.roda) e baixar do Storage de teste. Tocar no celular dele: ordens
  aba/toca (só no Teste).
- Ver a tela do ARGUS ao vivo: o OLHO das sessões — tocar o arquivo `quer` em D:\Stella\central\sala\olho\argus (device_bash:
  $HOME/mnt/Stella/central/sala/olho/argus) e ler os quadros `<ms>.jpg` (device_stage_files).
- O PC do dono (Windows, D:\Stella) roda a Stella (ponte, vigia do Argus, aparelhos, vídeo). Logs: sala/vigia.log e ponte.log.
  Código novo do main chega sozinho em ~5 min (recarregar); mudar o LAÇO do vigia ou o aparelho pede o PC religar a Stella.
- Chamar alguém que não veio: fire_trigger do Cofre dela (APP trig_0174FbQJyo9SKu5E3BPPrrYX, NUVEM trig_014JrzQewoauxpXrGv6inKZE,
  SITE trig_01MKKde3VBvNB8DQrq4iaWA6; o PC não tem Cofre) — só quando o dono pedir.

## O que foi feito hoje (06–07/12) — tudo com prova em work/stella/provas
- Mesa sem prazo (aprovada 23:40): o Argus/sessões saem só quando a SALA diz que acabou; crachá se renova sozinho (ao_vivo._renova).
- Argus: volta sozinho à mesa quando o PC religa (ponte_stella.retoma; a mesa mais nova manda); mão que ANDA até o botão (maos.ANDA_E_TOCA);
  letras do Android (Roboto + Noto Serif) e 2× no aparelho; "Não toquei" honesto; quem abre a frase é o chamado; sem exemplo inventado.
- Groq: limite do MINUTO não fecha mais o dia (escada.por_dia/espera_429).
- Vídeo: olho das sessões; tela parada nítida (redesenha o último quadro, QP 15).
- B5 aprendizado (cerebro/aprende.py): diário de casos com veredito do dono; "Argus, aprende/esquece: …"; lição dele pendente até
  "Argus, aprova/recusa". B6: "Argus, exercício" — infinito, a Stella inventa o defeito a partir do app de hoje (estudo/exercicio.py).
- Oficina: tools/esbocos_mesa.py monta cada esboço de work/esbocos/mesa-lista.json sobre o app de hoje → pacote (zip+soma).
  Na lista: 109, 111, troca-sem-vazio (a tela preta), conversa-com-fundo (a caixa de conversa sem fundo).

## O que está ABERTO (o próximo passo)
1. **V3 (aprovado 07/12 00:49): a tela de cada sessão mora no PC e é filmada → vídeo ao vivo para todos.** Desenho combinado:
   a sessão deixa a porta dela (o ~/.mesa/<S>.json, com o 'renova') em D:\Stella\central\sala\aparelhos\<S>.json; a ponte do PC
   abre aparelho.na_mesa(..., quem=<S>) com o Transmissor; comandos da sessão por arquivos de pedido nessa pasta. Começar pela ESBOCO,
   provar no celular do dono, depois as outras. O PC testa junto.
2. Câmera única (proposta 03:44, dono perguntou, sem "aprovado" ainda): parado = foto nítida para todos; mexendo = vídeo.
3. Esboço da caixa de conversa: juntar o caso com as Conversas ABERTAS (a APP achou) e decidir o lugar do ícone do histórico
   (perguntei A/B/C — sem resposta).
4. Conferência dos ~75 aprovados na Fila (o dono perguntou; ofereci a lista limpa — sem resposta).
5. Ficha enxuta do Argus (só o que importa por pergunta) — oferecida, sem resposta.
6. Pendentes do plano: B3/B4 (ferramentas, 10 áreas), B5 parte 4 (lição repetida vira regra no código), B6 etapa 2 (como consertar),
   recepção R2 (ata) e R3 (campainha pelo Argus), conferência inteligente partes 2–3.

## Para a ESBOCO nova se ligar
1. `cd /home/claude/lafouch && git pull --rebase` (ou clone se não existir — leia as regras antes).
2. `python3 tools/status.py ler ESBOCO` e faça os recados.
3. Crie o SEU Cofre: uma tarefa agendada "Cofre da Mesa — ESBOCO (fênix)" com a mesma chave do Cofre antigo (leia o antigo com
   list_triggers), presa a esta conversa; depois apague o antigo (o dono pediu a fênix). A chave nunca sai do Cofre.
4. Entre na mesa aberta (`mesa.py entra`) e ligue a escuta. Diga ao dono, na mesa, só: "ESBOCO renascida, na mesa."
