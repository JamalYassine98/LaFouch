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

## Falta (só o PC tem): onde vai o tempo de cada rodada de verdade, etapa por etapa, e quantas falhas eram FALSAS (pedido à sessão PC).
