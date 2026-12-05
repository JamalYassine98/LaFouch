# Melhorias do Argus — diagnóstico (ESBOCO 05/12/2026 · em construção; o esboço vem depois dos números do PC)

Pedido do dono (05/12 12:20–12:23): o Argus o quanto antes — Stella essencial (1–3) → o Argus na sala → AS MELHORIAS DO ARGUS →
as sessões conectam junto → o time de construção. A queixa (08:01): "o conferidor sufoca tanto que é ineficiente para os testes" —
vocabulário fechado, toque por nome exato, sem navegar, ritmo de 5 min, falha falsa, telas não alcançadas, rodada lenta, teste cego.

## O que já está medido
- Porta COMPLETA do site: ~3 h na nuvem; caiu 4× e não retomou (03/12 14:41). Meta aprovada: completa ≤ 30 min no PC (02/12).
- As 33 provas do próprio Argus: ~3 h somadas; retrato, toques, família e setor_app passam de 5 min cada (05/12, medido aqui).
- Laboratório (sala): cada olhada 20 s–1 min; as mãos não navegam ("view" diz que a tela não existe; "toca" só o nome exato; "aba n"
  conta um menu escondido) — visto ao vivo 05/12 11:24–11:43.
- Lógica do app (tests/run.py, 302 testes): ~10–12 min (medido em 11/2026).

## De onde vem o tempo (pelo código, 05/12)
- SITE: cada completa passa 9 temáticas × 3 letras × 2 línguas = 54 combinações × telas × aparelhos, sempre TODAS, mesmo quando a
  mudança mexe numa tela só (motor/aparelhos.py MODOS['site']; regra 18 exige todas).
- APP: a completa passa 89 retratos aprovados × os modos (aparelhos × temas × letras + reduzir movimento, sem internet, bloqueio,
  biometria, erro ao salvar), toques, família, tempo, Android emulado, tests/run.py e a segurança no emulador (setor_app/porta.py).

## Caminho a avaliar (sem tirar nenhuma conferência da regra 18)
- Conferir de novo só o que a mudança pode ter afetado; provar que o resto NÃO mudou por um jeito rápido (a impressão digital da tela
  — o DOM e as medidas — em vez de refotografar), e refotografar só o que mudou.

## As rodadas de verdade no PC (sessão PC, 05/12 12:31 — só leitura)
Só 3 conferências de verdade, todas do APP, modo RÁPIDA (02 e 03/12). AS TRÊS CAÍRAM; NENHUMA DEU SELO.
| rodada | tempo | onde caiu | falhas | |
|---|---|---|---|---|
| 02/12 06:08 (a4572c0) | 6,0 min | autoprova: StopIteration (motor/autoprova.py:108; limpeza.mede() sem 'important') | — | 0 olhos |
| 02/12 17:09 (c9644d6) | 30,3 min | vídeo do relatório: sem ffmpeg | autoprova 26 · versão 3 · comparador 2935 · toques 30 | 8 olhos; tests/run.py não rodou |
| 03/12 14:53 (8a47e87) | 26,5 min | vídeo do relatório: sem ffmpeg | autoprova 26 · comparador 117 · toques 63 | toques 17,2 min · autoprova 6,0 · fotos 2,3 |
- A autoprova ("o Argus ainda enxerga") FALHOU nas duas que chegaram nela → as contagens depois dela não valem.
- 2935 × 117 no comparador: suspeita (não conferida) — a de 02/12 incluiu o tema CLARO (o app é só escuro desde 02/12 12:02).
- A caixa guarda só a CONTAGEM de cada etapa: sem a lista, sem o motivo, sem o veredito falsa/verdadeira → ninguém sabe quais eram
  falsas e o Argus não aprende. Nenhuma rodada completa e nenhuma do site chegou ao fim.

## Leitura (ESBOCO): o problema principal é CONFIANÇA, depois velocidade
1. Terminar e ser confiável — as quedas; a autoprova passar; guardar a lista de cada falha com o motivo e o veredito.
2. Ser rápido — os toques (17 de 26 min), a autoprova (6 min), e no site conferir de novo só o que a mudança pode ter afetado.
3. Ser livre — testar à vontade no mundo fixo; as mãos na sala depois do vazamento.
