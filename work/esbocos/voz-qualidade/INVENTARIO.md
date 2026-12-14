# INVENTÁRIO para arrumar ANTES dos sentidos da Stella (dono 06/12 15:37–15:38: "para não gerar um amontoado de lixo… bem limpinho")
ESBOCO · só leitura · nada foi movido nem apagado. Substitui o voz-fonemas/INVENTARIO-FERRAMENTA-VOZ.md (03/12), que vai para obsoletos
quando este for aprovado (regra 7). Toda mudança daqui: ramo backup-AAAA-MM-DD-antes-arrumacao-stella conferido + contagem antes/depois (regra 8).

"Usado de verdade" = pedidos que o plantão do PC rodou (central/feitos, 130 pedidos até 06/12 15:20).
Destinos: FICA · MUDA (para outro lugar) · JUNTA (com quem faz o mesmo) · OBSOLETO (work/obsoletos) · CONFERIR (rodar e ver).

## 1. Ferramenta de VOZ (work/stella/ferramentas/voz)
| Peça | O que faz | Usado de verdade | Destino proposto |
|---|---|---|---|
| porta.py · motor.py · motor_codigo.py · cache.py · lugares.py · LEIA.md | despacho, motor quente, modelos na RAM, endereços | todo pedido | FICA |
| escolha.py | a régua escolhe entre tomadas | 8× (até 04/12) | FICA (vira o "escolhe" do sentido) |
| pc/VOZ.py + VOZ.bat | janela do dono: gerar e ensinar pelo ouvido | — (aberto pelo dono) | DONO 06/12 15:48: o "ensinar pelo ouvido" é bom para o tempo livre, mas mora no APP / Central Stella, nunca num .bat no PC → esboço futuro; o .bat vai para OBSOLETO quando a versão no app existir |
| geracao/desenho.py | Qwen3-TTS: desenho e clone | 24× (hoje) | FICA (gerador) |
| geracao/fonemas.py | Kokoro com fonemas travados | 15× (hoje) | FICA (gerador); sai a etapa C-melodia |
| geracao/troca.py | troca de timbre (Chatterbox VC) | 14× (hoje) | FICA (acabamento: o timbre da ficha) |
| geracao/chatterbox_fala.py | Chatterbox multilíngue | 6×, não instalou (pkuseg) | FICA em teste |
| geracao/prosodia.py · geracao/melodia.py | esticar tempos / redesenhar o tom | 4× (até 04/12) | OBSOLETO — consertos à mão (dono 03/12 22:43) |
| regua/sons.py · confere.py · ritmo.py | Whisper + sons por palavra + ritmo × espelho | 16× ("audios") | FICA — vira o ÓRGÃO do ouvido |
| regua/estudo.py | alinha palavra por palavra | 6× | FICA (peça do órgão) |
| regua/ouvido.py | o ouvido que APRENDE com exemplos (dono 04/12) | dormindo | MUDA para os sentidos da Stella |
| regua/aprende.py + regua/erros/ | ensinar pelo ouvido do dono; banco de erros | 6× | JUNTA no caderno da Stella (aprendizado do sentido) |
| regua/medidas.py | números do robótico (03/12) | 5× | JUNTA com medir/robotico.py (06/12) |
| regua/natural.py (UTMOS) · regua_forte.py (sílaba forte) | nota de naturalidade · sílaba tônica | 3× · ? | CONFERIR — a ESBOCO roda e mede sozinha (dono 15:48: "não lembro se funcionava"); só leva ao dono o resultado |
| verdade/dicionario_fonemas*.json | como cada palavra deve soar (pt-BR, es-PY) | sim | FICA — é o "livro" |
| verdade/espelho*.json · limites_humanos_es.json | ritmo/melodia/limites dos nativos | sim | FICA (o espelho argentino = o "errado") |
| verdade/espelho_fala.py · sotaque.py | constroem a verdade (nativos, PY × rio da Prata) | 1× · 1× | FICA (ferramentas da verdade) |
| verdade/vozes/argus.wav · paraguaio-b0be.wav | timbre do Argus e a origem dele | sim | MUDA para robos/argus/identidade/voz (já decidido 06/12 11:11) |
| verdade/vozes/guardiao.wav | o timbre ANTERIOR do Argus (até 03/12 23:31) | não | OBSOLETO |
| verdade/vozes/mistura-py-3.wav | mistura de paraguaios (03/12) | não achei uso | CONFERIR — a ESBOCO descobre o que é e explica em uma linha (dono 15:48: "não sei o que é") |
| provas/*.wav | casos bom/ruim das provas | provas | FICA |

## 2. Os estudos do ouvido (56 arquivos: 54 .py + 2 .json, lidos por dentro pela ESBOCO em 13/12) — FEITO (dono 13/12 21:53 "Sim"): os 21 + o material em work/stella/escola/voz/, os 31 + 2 .json em work/obsoletos/voz-estudos-13-12/; os 2 de juntar continuam em medir/ até o dono escolher
Nenhum é usado pelo código vivo (ferramentas/voz só cita o ouvir_placa num comentário). Leem o material AO LADO (../gabarito_entonacao.json,
../argus-prova, ../cartilha, ../limpos): o que fica vai JUNTO com ele para a escola (work/stella/escola/voz/), com backup e contagem.
**FICAM — a escola da voz (21):**
- a base comum (os outros importam): entonacao (o ouvido da melodia) · sheismo_exame (palavras, sons, o alinhamento) · entonacao_lugar ·
  entonacao_escola (só o tipo/melodia que os outros usam; o estudo dele reprovou) · cartilha_escola_base · estudo_ouvidos_base (o Whisper) ·
  prova_extra (a prova de sempre) · limpo_passo1 (as pistas e os estragos) · limpo_metal (o ouvido do metal)
- as matérias em curso: estuda_gabarito (entonação: 76% pt) · exercicio_entonacao (a regra do professor, regra_pergunta.npy) ·
  bons_professores · pronuncia (a próxima matéria; a pista do "s" ainda não separou)
- as provas vivas: argus_prova · identidade_passo1 (aprovada) · sheismo (passou no controle) · ouvido_gente (o ouvido de gente, pedido
  'estuda') · ouvir_placa (o dono ainda decide 1 som em ~1.500)
- o material: baixa_cv22 · extrai_melodia · monta_gabarito_tatoeba
**JUNTAR (2):** gera_no_jeito — FEITO 13/12: o estúdio (geracao/fala.py) ficou o único gerador; gera_no_jeito e chatterbox_fala em work/obsoletos · robotico = as medidas do robótico
  que o inventário mandava juntar em regua/medidas.py (ainda não juntadas; lê /tmp/nat)
**OBSOLETOS — o estudo acabou (31 + os 2 .json), cada um com o resultado no ESBOCO.md:**
- de 06/12, presos a /tmp de uma máquina que não existe mais: medir · analisa · ouvido (nome igual ao regua/ouvido.py) · fonemas ·
  fonemas_es · calibra_pt · sotaque_ouvido · brpt_juiz · brpt_juiz2 · calibra_regras (só o tʃ valeu) · exame_ouvido · juiz_wik ·
  baixa_wikcionario · baixa_commonvoice (o v17; o cv22 o substituiu) · sotaque_frase (+ sotaque_frase.json)
- reprovados ou superados: entonacao_passo1 · entonacao_passo2 (→ entonacao_lugar) · cartilha_escola (3 de 9) · palavras_nativos ·
  palavras_exame (controle 2 reprovado) · pronuncia_passo1 (não separou) · exercicio_pedaco (não passou) · estudo_ouvidos ·
  estudo_dois_ouvidos · prova_dificil · estudo_livro · estudo_professores (o lote ElevenLabs) · sotaque_ouvidos (+ sotaque_ouvidos.json) · sotaque_lote2 ·
  sotaque_seguro (o BR×PT não chegou aos 99%)
- placa_disputa: media o Ollama na placa — o motor do PC saiu de vez em 11/12

## 3. Esboços de voz (work/esbocos) — 5 pastas para UMA
voz-argus (V4, 6 itens) · voz-fala (25 itens, .bat de instalar vozes dos robôs) · voz-fonemas (DESENHO aprovado 03/12 + estudos) ·
voz-motor-quente (COMO-FAZER) · voz-qualidade (hoje). Destino: o DESENHO aprovado e o que segue valendo → voz-qualidade; o superado → OBSOLETO.

## 4. GESTO / animação
Repo (work/stella/ferramentas/gesto): porta.py, regua.py, detalhe.py (LivePortrait, 10 pedidos até 03/12) · provas/ = 7 vídeos (~50 MB no
repositório PÚBLICO). PC (D:\Stella\ferramentas\gesto): LivePortrait, ditto-talkinghead, teste-fala. Esboço work/esbocos/animacao.
Destino: porta/regua/detalhe FICAM (regua.py = os OLHOS no próprio rosto → sentidos da Stella); vídeos de prova → CONFERIR (sair do
repositório público para o PC); ditto e teste-fala → FICAM (dono 06/12 15:48: "fica, vai ser nosso próximo passo").

## 5. CÉREBRO e CENTRAL da Stella
cerebro/caderno.py · cotas.py · escada.py — FICAM (em uso). central/lugar.py · vigia.py · plantao.py · ponte_stella.py · saude.py ·
presenca.mjs · stella.pyw · nuvem/ — FICAM (em uso). instalar-argus.bat · instalar_wsl.sh — CONFERIR (nome "argus" num instalador da Stella).

## 6. No PC do dono (D:\Stella) — fora do repositório
- central/voz/<id> (uma pasta por pedido, cada uma com cópia do argus.wav) · central/resultados · central/feitos: CRESCEM sem limite →
  regra única de limpeza (guardar o que o dono aprovou e os últimos N dias; o resto sai, com o sim do dono).
- ferramentas/voz/dados: vozes-paraguai (só rio-platense) + commonvoice-17 (pt completo, es pela metade) → JUNTA (o rio-platense já está no 17).
- ferramentas/voz/aprendizado/espelho-claude: as gravações da voz do Claude (só medir, nunca no repositório) → FICA.
- ferramentas/voz/qwen-tts (venv) FICA · chatterbox-mtl (venv que não instalou) → CONFERIR.

## Ordem proposta (cada passo com prova e o sim do dono)
1. Dono aprova os destinos. 2. Backup conferido. 3. Mudanças em fatias (uma área por vez, a prova da área antes e depois).
4. Trava no Argus: acusa duas peças que fazem o mesmo, script solto fora do lugar e pasta de pedidos sem limite.

## Ritmo (dono 06/12 15:48: "são coisas demais… tenho receio de errar, vamos tranquilo")
Uma decisão por vez, em linguagem simples; o que dá para descobrir rodando, a ESBOCO descobre sozinha e só traz a conclusão.
