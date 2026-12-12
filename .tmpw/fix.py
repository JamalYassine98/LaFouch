import re,sys
sys.path.insert(0,'.tmpw')
PT=re.compile(r"ção|ão\b|ões|\btô\b|\bpra\b|\bmeu\b|\bminha\b|\besse\b|\bhoje\b|\bquero\b|\bvou\b|\bfoi\b|\bestou\b|\bfaz\b|\bsem\b|\bnov[oa]\b|\bano\b|\bdia\b|\bmês\b|\bdo\b|\bda\b|\bcom\b|\buma?\b|\bgraças\b|\bsócio\b|\bnatal\b|\bpáscoa\b|\bfesta\b|\bquase\b|\bfim\b|\bdepois\b|\bsonhos\b|\bobrigado\b|\bé\b|\bnão\b|\bvocê|\bvamos cantar|\bparabéns|\bsegunda|\bquarta|\bdomingão|\bbom\b|\bvelho\b|\bmais\b|\btudo\b|\bfeliz natal|\bcasa\b|\bferiad[ãa]o|\bdescansar fora|\bacordado|\bdormindo|\bpassou|\bmeia|\bmulher|\bsozinho|\bsofrimento|\bno ano|\bdiz\b",re.I)
for f in sys.argv[1:]:
    out=[]
    for ln in open(f,encoding='utf8'):
        if ln.startswith('EJ '):
            items=[x.strip() for x in ln[3:].rstrip('\n').split(' // ')]
            keep=[x for x in items if not PT.search(x)]
            for x in items:
                if x not in keep: print('SAI',x)
            if len(keep)<4: print('POUCOS',len(keep),keep)
            ln='EJ '+' // '.join(keep)+'\n'
        out.append(ln)
    open(f,'w',encoding='utf8').writelines(out)
