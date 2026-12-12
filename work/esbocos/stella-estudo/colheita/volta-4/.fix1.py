m = {
"confere a tela de início, {robo}": "oye {robo}, revisa la pantalla de inicio",
"confere o menu do app, {robo}": "oye {robo}, mira el menú",
"confere o modo escuro, {robo}": "revisa el modo oscuro, {robo}",
"confere a letra do app, {robo}": "oye {robo}, mira las letras de la app",
"confere o botão voltar, {robo}": "revisa el botón de atrás, {robo}",
"confere se o app trava, {robo}": "mira si la app se cuelga, {robo}",
"confere a velocidade do app, {robo}": "revisa qué tan rápida va la app, {robo}",
"confere a busca do app, {robo}": "oye {robo}, mira el buscador",
"confere as fotos do app, {robo}": "oye {robo}, mira las imágenes",
"confere a janela de baixo, {robo}": "mira la ventanita de abajo, {robo}",
"gira a tela e olha, {robo}": "voltea la pantalla y mira, {robo}",
"confere as notificações, {robo}": "oye {robo}, mira los avisos",
}
s = open('.es1.txt', encoding='utf-8').read()
for a, b in m.items():
    assert a in s, a
    s = s.replace(a, b)
open('.es1.txt', 'w', encoding='utf-8').write(s)
