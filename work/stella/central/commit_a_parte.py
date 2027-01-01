"""UM COMMIT, À PARTE: o projeto inteiro num ponto dele, numa pasta só dessa vez, sem mexer na de sempre. Serve à conferência do app (caixa_do_pc) e aos estudos (estuda)."""
import glob, os, shutil, subprocess

GUARDA = 2      # cada um ocupa uns 2 GB, e o disco é apertado: ficam os dois mais novos, além deste


def monta(commit, pasta, raiz, so_do_main=False):
    """→ (a pasta, o commit inteiro); ou ValueError, com o motivo"""
    git = lambda *a: subprocess.run(['git', '-C', raiz, *a], capture_output=True, text=True)
    git('fetch', '-q', 'origin'); c = git('rev-parse', '--verify', commit + '^{commit}').stdout.strip()
    if not c: raise ValueError('o commit %s não existe (nem depois de buscar)' % commit)
    if so_do_main and git('merge-base', '--is-ancestor', c, 'origin/main').returncode: raise ValueError('o commit %s não está no main' % commit[:12])
    d = os.path.join(pasta, c[:12])
    for velho in sorted((x for x in glob.glob(os.path.join(pasta, '*')) if x != d), key=os.path.getmtime)[:-GUARDA]: git('worktree', 'remove', '--force', velho); shutil.rmtree(velho, ignore_errors=True)
    git('worktree', 'prune')
    if not os.path.isdir(d):
        os.makedirs(pasta, exist_ok=True); r = git('worktree', 'add', '-f', '--detach', d, c)
        if r.returncode: raise ValueError('não montei o commit: ' + r.stderr[-300:])
    return d, c
