#!/usr/bin/env python3
"""OS ESBOÇOS NA MESA (oficina, dono 06/12 21:50 + 23:04 "ainda ta aquele bug de nenhum esboço da mesa"; work/esbocos/oficina-mesa/ESBOCO.md).

Cada esboço esperando o dono (work/esbocos/mesa-lista.json) vira uma versão de VERDADE do app de teste, que o dono abre e usa no
celular: o app de hoje (a pasta --raiz, o mesmo código que vai para o /teste/) + a mudança do esboço (mudanca.patch e arquivos/),
montado com o mesmo build.js. Sai em <saida>/<id>/ (com esboco.json, que o app lê para a faixa "ESBOÇO · nome" + Decidir) e a
lista em <saida>/lista.json (o botão Esboços da Reunião). Esboço cuja mudança não entra mais no app de hoje NÃO vai à lista — sai
o motivo, para a ESBOCO refazer (nunca um esboço velho fingindo ser o de hoje).

  python3 tools/esbocos_mesa.py --raiz <app de hoje> --lista work/esbocos/mesa-lista.json --saida _site/teste/esbocos
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

PARTES = ('src', 'www', 'lib', 'build.js', 'docs/novidades.json', 'work/stella/casa.py', 'work/stella/robos/argus/motor/js')
CAMPOS = ('id', 'nome', 'desde', 'onde')


def monta(raiz, pasta_esboco, destino):
    """o app de hoje + a mudança do esboço, montado; devolve None (deu certo) ou o motivo."""
    c = tempfile.mkdtemp(prefix='esb_')
    try:
        for p in PARTES:
            o = os.path.join(raiz, p)
            if os.path.isdir(o): shutil.copytree(o, os.path.join(c, p))
            elif os.path.isfile(o): os.makedirs(os.path.dirname(os.path.join(c, p)) or c, exist_ok=True); shutil.copy2(o, os.path.join(c, p))
        patch = os.path.join(pasta_esboco, 'mudanca.patch')
        if not (os.path.isfile(patch) and os.path.getsize(patch)): return 'sem mudanca.patch (o esboço ainda não é montável)'
        r = subprocess.run(['patch', '-p1', '-s', '-f', '--no-backup-if-mismatch', '-r', '-', '-i', patch], cwd=c, capture_output=True, text=True)
        if r.returncode: return 'a mudança não entra no app de hoje: ' + (r.stdout or r.stderr).strip().splitlines()[0][:160]
        arq = os.path.join(pasta_esboco, 'arquivos')
        if os.path.isdir(arq): shutil.copytree(arq, c, dirs_exist_ok=True)
        b = subprocess.run(['node', 'build.js'], cwd=c, capture_output=True, text=True)
        if b.returncode: return 'o build falhou: ' + (b.stderr or b.stdout)[:160]
        shutil.rmtree(destino, ignore_errors=True); shutil.copytree(os.path.join(c, 'www'), destino)
        return None
    finally:
        shutil.rmtree(c, ignore_errors=True)


def main(a=None):
    p = argparse.ArgumentParser(); p.add_argument('--raiz', default='.'); p.add_argument('--lista', required=True)
    p.add_argument('--saida', required=True); p.add_argument('--esbocos', default=None, help='onde ficam as pastas (padrão: ao lado da lista)')
    a = p.parse_args(a)
    itens = json.load(open(a.lista, encoding='utf-8')); base = a.esbocos or os.path.dirname(os.path.abspath(a.lista))
    os.makedirs(a.saida, exist_ok=True); pronta, falhas = [], []
    for e in itens:
        falta = [k for k in CAMPOS + ('pasta',) if not e.get(k)]
        if falta: falhas.append((e.get('id', '?'), 'faltam campos: ' + ', '.join(falta))); continue
        motivo = monta(a.raiz, os.path.join(base, e['pasta']), os.path.join(a.saida, e['id']))
        if motivo: falhas.append((e['id'], motivo)); continue
        ficha = {k: e[k] for k in CAMPOS}
        json.dump(ficha, open(os.path.join(a.saida, e['id'], 'esboco.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        pronta.append(ficha)
    json.dump(pronta, open(os.path.join(a.saida, 'lista.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for i, m in falhas: print('FORA DA LISTA %s: %s' % (i, m))
    print('esboços na mesa: %d (%s)' % (len(pronta), ', '.join(x['id'] for x in pronta) or 'nenhum'))
    return pronta, falhas


if __name__ == '__main__':
    main()
