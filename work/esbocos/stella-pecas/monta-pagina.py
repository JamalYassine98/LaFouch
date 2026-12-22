"""Monta a pagina "Stella viva no quarto": o tocador com ela (o html do pnpm cli export), a vida (vida.js) e os botoes (pagina.js).
python3 monta-pagina.py exportada.html medidas.vida.json pagina.html      (pagina.html ja existe: troca so o miolo)"""
import sys
ex,me,pg=[open(a).read() for a in sys.argv[1:4]]; ini=lambda x:x.index('<script>\n/*! OpenBone'); i=ini(pg); a=ini(ex); b=ex.rindex('</body>')
open(sys.argv[3],'w').write(pg[:i]+ex[a:b]+'<script>'+open('vida.js').read()+'const MEDIDAS='+me+';\n'+open('pagina.js').read()+'</script>\n</body>\n</html>\n')
