# IDEIAS 23 · só na CÓPIA de teste do kit (/tmp/kitsite): deixa o motor da Lana (MOCHI) acessível para o esboço. Nunca mexe no www/.
import os,sys; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
def prepara():
  kit.prep_site(); f=os.path.join(kit.SITE,'js','lf-site.js'); s=open(f).read()
  if '__LXMOCHI' not in s:
    s=s.replace('    var MOCHI=(function(){','    window.__LXMOCHI=function(){return MOCHI.apply(this,arguments)};window.__LXMSVG=function(){return mochiSvg()};\n    var MOCHI=(function(){',1)
    open(f,'w').write(s)
  return kit
