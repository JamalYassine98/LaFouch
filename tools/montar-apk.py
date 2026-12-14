#!/usr/bin/env python3
"""Monta o APK do LaFouch NESTE PC, sem o GitHub (esboço aprovado pelo dono em 01/12/2026: work/pc/ESBOCO-ROTEIRO-APKS.md).
Faz os mesmos passos, na mesma ordem, do .github/workflows/build-apk.yml (que vai para work/obsoletos/ quando o GitHub sair).

Uso (o dono roda num terminal, porque o openssl pede a frase da chave):
  python3 tools/montar-apk.py --canal oficial
  python3 tools/montar-apk.py --canal teste      (só depois que a APP entregar o tools/canal.js)

Só montar quando o dono pedir (regra 21 do CLAUDE.md).
A chave fica sempre trancada em D:\\LaFouch\\LaFouch-chaves\\chave-nova.enc (casa.pc_lafouch; até 14/12 em C:\\Users\\jamal); ela é aberta numa pasta temporária só durante
a montagem e apagada no fim, mesmo se der erro. Nenhuma senha ou chave fica no projeto (regra 22)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile

RAIZ = casa.raiz()
CASA = os.path.expanduser('~')   # a pasta do usuário (o SDK do Android, o npm, o .android)
CHAVE_ENC = casa.pc_lafouch('LaFouch-chaves', 'chave-nova.enc')   # as pastas do dono no PC: um lugar só (casa.pc_lafouch)
SAIDA = casa.pc_lafouch('LaFouch-apks')
SHA1_CERTO = 'D4:73:0F:A7:53:0E:71:19:AF:15:86:A5:90:50:B0:AD:DE:23:62:E9'  # conferido pelo dono em 01/12 (registro do robô)
SENHA_DEBUG = 'android'  # senha padrão da chave de depuração (igual ao build-apk.yml); quem protege a chave é a frase
APELIDO = 'androiddebugkey'
CANAIS = {
    'oficial': {'projeto': 'lafouch-2f6bd', 'pacote': 'com.lafouch.app', 'arquivo': 'LaFouch-{n}.apk'},
    'teste': {'projeto': 'lafouch-teste', 'pacote': 'com.lafouch.app.teste', 'arquivo': 'LaFouch-Teste-{n}.apk'},
}
WIN = os.name == 'nt'


class Para(Exception):
    pass


def passo(t):
    print('\n== ' + t, flush=True)


def roda(cmd, cwd=None, env=None, captura=False, **kw):
    """Roda um comando; se falhar, PARA com a mensagem (nunca segue pela metade)."""
    r = subprocess.run(cmd, cwd=cwd, env=env, text=True, capture_output=captura, shell=WIN and isinstance(cmd, str), **kw)
    if r.returncode:
        msg = (r.stderr or r.stdout or '').strip()[-1500:] if captura else ''
        raise Para('o comando falhou: %s\n%s' % (cmd if isinstance(cmd, str) else ' '.join(cmd), msg))
    return r.stdout if captura else ''


def acha(nome, *dicas):
    """Acha um programa no caminho de busca ou numa das pastas dadas."""
    for d in dicas:
        for ext in (('.exe', '.cmd', '.bat', '') if WIN else ('',)):  # no Windows, o arquivo sem extensão é o atalho do bash
            p = os.path.join(d, nome + ext)
            if os.path.isfile(p):
                return p
    p = shutil.which(nome)
    if p:
        return p
    raise Para('não achei o programa "%s"' % nome)


def ferramentas():
    sdk = os.environ.get('ANDROID_HOME') or os.environ.get('ANDROID_SDK_ROOT') or os.path.join(CASA, 'AppData', 'Local', 'Android', 'Sdk')
    if not os.path.isdir(os.path.join(sdk, 'platforms')):
        raise Para('não achei o Android SDK (ANDROID_HOME=%s)' % sdk)
    bt = sorted(glob.glob(os.path.join(sdk, 'build-tools', '*')))
    if not bt:
        raise Para('o Android SDK não tem build-tools')
    java_home = os.environ.get('JAVA_HOME', '')
    keytool = acha('keytool', os.path.join(java_home, 'bin')) if java_home else acha('keytool')
    return {
        'sdk': sdk,
        'apksigner': acha('apksigner', bt[-1]),
        'keytool': keytool,
        'openssl': acha('openssl', r'C:\Program Files\Git\usr\bin', '/usr/bin'),
        'node': acha('node'),
        'npm': acha('npm'),
        'npx': acha('npx'),
        'firebase': acha('firebase', os.path.join(CASA, 'AppData', 'Roaming', 'npm')),
        'git': acha('git'),
    }


def confere(f, canal):
    passo('1. Conferindo o que precisa')
    g = lambda *a: roda([f['git'], '-C', RAIZ] + list(a), captura=True).strip()
    if g('rev-parse', '--abbrev-ref', 'HEAD') != 'main':
        raise Para('a pasta não está no ramo main')
    sujo = [l for l in g('status', '--porcelain', '--untracked-files=no').splitlines() if l.strip()]
    if sujo:
        raise Para('o main tem mudanças sem commit:\n  ' + '\n  '.join(sujo))
    roda([f['node'], 'build.js', '--check'], cwd=RAIZ)
    if not os.path.isfile(CHAVE_ENC):
        raise Para('falta a chave trancada em ' + CHAVE_ENC)
    if canal == 'teste' and not os.path.isfile(os.path.join(RAIZ, 'tools', 'canal.js')):
        raise Para('o canal de teste ainda não existe: falta o tools/canal.js, que a APP está fazendo (Fases 2+3)')
    n = re.search(r'lafouch-v(\d+)', open(os.path.join(RAIZ, 'www', 'sw.js'), encoding='utf-8').read())
    if not n:
        raise Para('não achei a versão (lafouch-vNNN) no www/sw.js')
    print('ok: main limpo, app.js em dia, SDK, Java e chave; versão', n.group(1))
    return n.group(1), g('rev-parse', 'HEAD')


def testes():
    passo('2. Testes automáticos (tests/run.py)')
    env = dict(os.environ, TZ='America/Asuncion', PYTHONUTF8='1')
    roda([sys.executable, os.path.join('tests', 'run.py')], cwd=RAIZ, env=env)


def copia_limpa(f, commit, tmp):
    """Pasta temporária fora do projeto com o commit exato (quebras de linha como no robô), para nunca sujar a pasta de trabalho."""
    passo('3. Cópia limpa do commit %s numa pasta temporária' % commit[:8])
    d = os.path.join(tmp, 'app')
    roda([f['git'], '-C', RAIZ, '-c', 'core.autocrlf=false', 'worktree', 'add', '-q', '--detach', d, commit])
    roda([f['git'], '-C', d, 'config', 'core.autocrlf', 'false'])
    roda([f['git'], '-C', d, 'checkout', '-q', '--', '.'])
    roda([f['npm'], 'install', '--legacy-peer-deps', '--no-audit', '--no-fund'], cwd=d)
    roda([f['node'], 'build.js'], cwd=d)
    roda([f['npx'], 'cap', 'add', 'android'], cwd=d)
    return d


def google_services(f, canal, d):
    passo('4. google-services.json direto do Firebase (%s)' % CANAIS[canal]['projeto'])
    c = CANAIS[canal]
    lista = json.loads(roda([f['firebase'], 'apps:list', 'ANDROID', '--project', c['projeto'], '--json'], captura=True))
    ids = [a['appId'] for a in lista.get('result', []) if a.get('packageName') == c['pacote']]
    if not ids:
        raise Para('o projeto %s não tem o app Android %s (é da NUVEM criar)' % (c['projeto'], c['pacote']))
    destino = os.path.join(d, 'android', 'app', 'google-services.json')
    if os.path.exists(destino):  # o Firebase não escreve por cima; sempre o arquivo novo
        os.remove(destino)
    roda([f['firebase'], 'apps:sdkconfig', 'ANDROID', ids[0], '--project', c['projeto'], '--out', destino], captura=True)
    gs = json.load(open(destino, encoding='utf-8'))
    if gs['project_info']['project_id'] != c['projeto']:
        raise Para('o google-services.json não é do projeto ' + c['projeto'])
    if not any(x['client_info']['android_client_info']['package_name'] == c['pacote'] for x in gs['client']):
        raise Para('o google-services.json não tem o pacote ' + c['pacote'])
    print('ok: %s / %s' % (c['projeto'], c['pacote']))


def ajustes(d):
    passo('5. Ajustes do Android (iguais aos do build-apk.yml)')
    res = os.path.join(d, 'android', 'app', 'src', 'main', 'res')
    man = os.path.join(d, 'android', 'app', 'src', 'main', 'AndroidManifest.xml')
    # sons dos avisos
    os.makedirs(os.path.join(res, 'raw'), exist_ok=True)
    for s in glob.glob(os.path.join(d, 'www', 'sons', '*.mp3')):
        shutil.copy(s, os.path.join(res, 'raw'))
    # permissões: câmera, avisos e biometria (antes de <application, como o sed do robô)
    m = open(man, encoding='utf-8').read()
    if 'android.permission.CAMERA' not in m:
        m = m.replace('<application', '<uses-permission android:name="android.permission.CAMERA" />\n    <uses-feature android:name="android.hardware.camera" android:required="false" />\n    <application', 1)
    if 'android.permission.POST_NOTIFICATIONS' not in m:
        m = m.replace('<application', '<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />\n    <application', 1)
    if 'android.permission.USE_BIOMETRIC' not in m:
        m = m.replace('<application', '<uses-permission android:name="android.permission.USE_BIOMETRIC" />\n    <application', 1)
    open(man, 'w', encoding='utf-8', newline='\n').write(m)
    # impressoras térmicas e cor da janela inicial (os mesmos programas do robô)
    roda([sys.executable, os.path.join('tools', 'patch-android-impressora.py'), 'android'], cwd=d)
    roda([sys.executable, os.path.join('tools', 'patch-android-tema.py'), os.path.join('android', 'app', 'src', 'main', 'res')], cwd=d)
    # ícone das notificações (escudo da loja)
    for p in glob.glob(os.path.join(d, 'assets', 'notif', 'drawable-*')):
        shutil.copytree(p, os.path.join(res, os.path.basename(p)), dirs_exist_ok=True)
    open(os.path.join(res, 'values', 'lf_notif.xml'), 'w', encoding='utf-8', newline='\n').write(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="lf_notif">#7e4a6e</color></resources>\n')
    m = open(man, encoding='utf-8').read()
    if 'default_notification_icon' not in m:
        meta = ('    <meta-data android:name="com.google.firebase.messaging.default_notification_icon" android:resource="@drawable/ic_stat_lafouch" />\n'
                '    <meta-data android:name="com.google.firebase.messaging.default_notification_color" android:resource="@color/lf_notif" />\n')
        m = m.replace('</application>', meta + '</application>', 1)
        open(man, 'w', encoding='utf-8', newline='\n').write(m)
    # ícone do app: pronto no projeto; para se faltar algum
    shutil.copytree(os.path.join(d, 'assets', 'android-res'), res, dirs_exist_ok=True)
    for dpi in ('mdpi', 'hdpi', 'xhdpi', 'xxhdpi', 'xxxhdpi'):
        for nome in ('ic_launcher', 'ic_launcher_round', 'ic_launcher_foreground', 'ic_launcher_background'):
            p = os.path.join(res, 'mipmap-' + dpi, nome + '.png')
            if not (os.path.isfile(p) and os.path.getsize(p)):
                raise Para('falta o ícone mipmap-%s/%s.png — o APK não sai sem o ícone da loja' % (dpi, nome))
    if not os.path.isfile(os.path.join(res, 'mipmap-anydpi-v26', 'ic_launcher.xml')):
        raise Para('falta o ícone adaptativo')
    print('ok: sons, permissões, impressoras, cor, ícones')


def abre_chave(f, tmp):
    passo('6a. Abrindo a chave (digite a frase nova quando o openssl pedir; nada aparece na tela)')
    aberta = os.path.join(tmp, 'chave.p12')
    r = subprocess.run([f['openssl'], 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-iter', '600000', '-in', CHAVE_ENC, '-out', aberta])
    if r.returncode or not os.path.isfile(aberta):
        raise Para('a frase não abriu a chave')
    return aberta


def compila(f, d, aberta):
    passo('6b. Copiando o app para o Android e compilando (gradlew assembleDebug)')
    roda([f['npx'], 'cap', 'sync', 'android'], cwd=d)
    andr = os.path.join(d, 'android')
    gw = os.path.join(andr, 'gradlew.bat' if WIN else 'gradlew')
    if not WIN:
        os.chmod(gw, 0o755)
    env = dict(os.environ, ANDROID_HOME=f['sdk'], ANDROID_SDK_ROOT=f['sdk'])
    roda([gw, 'assembleDebug', '--no-daemon',
          '-Pandroid.injected.signing.store.file=' + aberta,
          '-Pandroid.injected.signing.store.password=' + SENHA_DEBUG,
          '-Pandroid.injected.signing.key.alias=' + APELIDO,
          '-Pandroid.injected.signing.key.password=' + SENHA_DEBUG], cwd=andr, env=env)
    apk = os.path.join(andr, 'app', 'build', 'outputs', 'apk', 'debug', 'app-debug.apk')
    if not os.path.isfile(apk):
        raise Para('o Gradle terminou mas o APK não apareceu')
    return apk


def sha1_do_apk(f, apk):
    out = roda([f['apksigner'], 'verify', '--print-certs', apk], captura=True)
    m = re.search(r'SHA-1 digest:\s*([0-9a-fA-F]{40})', out)
    if not m:
        raise Para('não consegui ler a assinatura do APK')
    h = m.group(1).upper()
    return ':'.join(h[i:i + 2] for i in range(0, 40, 2))


def compila_assinado(f, d, aberta):
    """Plano A: o Gradle assina com a chave da pasta temporária (opções android.injected.signing.*, as do Android Studio).
    Plano B (do esboço), se o A não assinar com a chave certa: a chave vai para ~/.android/debug.keystore SÓ durante a montagem
    e é apagada no fim; a que já estiver lá (do Android Studio) é guardada e volta no lugar."""
    apk = compila(f, d, aberta)
    sha = sha1_do_apk(f, apk)
    if sha == SHA1_CERTO:
        return apk, sha
    print('o plano A assinou com outra chave (%s); indo para o plano B' % sha)
    pasta = os.path.join(CASA, '.android')
    os.makedirs(pasta, exist_ok=True)
    ks = os.path.join(pasta, 'debug.keystore')
    guardada = ks + '.lafouch-guardada'
    if os.path.exists(guardada):
        raise Para('já existe %s (de uma montagem interrompida): confira e devolva ao lugar antes' % guardada)
    tinha = os.path.exists(ks)
    if tinha:
        os.replace(ks, guardada)
    try:
        shutil.copy(aberta, ks)
        roda([os.path.join(d, 'android', 'gradlew.bat' if WIN else 'gradlew'), 'clean', '--no-daemon'], cwd=os.path.join(d, 'android'))
        apk = compila(f, d, aberta)
    finally:
        if os.path.exists(ks):
            os.remove(ks)
        if tinha:
            os.replace(guardada, ks)
    sha = sha1_do_apk(f, apk)
    if sha != SHA1_CERTO:
        raise Para('o APK saiu assinado com outra chave (%s): não foi entregue' % sha)
    return apk, sha


def main():
    ap = argparse.ArgumentParser(description='Monta o APK do LaFouch neste PC.')
    ap.add_argument('--canal', choices=sorted(CANAIS), required=True)
    canal = ap.parse_args().canal
    f = ferramentas()
    n, commit = confere(f, canal)
    testes()
    tmp = tempfile.mkdtemp(prefix='lafouch-apk-')
    d = None
    try:
        d = copia_limpa(f, commit, tmp)
        google_services(f, canal, d)
        ajustes(d)
        aberta = abre_chave(f, tmp)
        try:
            apk, sha = compila_assinado(f, d, aberta)
        finally:
            if os.path.exists(aberta):
                os.remove(aberta)
            print('cópia aberta da chave apagada:', not os.path.exists(aberta))
        passo('7. Assinatura conferida: SHA1 ' + sha)
        passo('8. Entregando')
        os.makedirs(SAIDA, exist_ok=True)
        final = os.path.join(SAIDA, CANAIS[canal]['arquivo'].format(n=n))
        shutil.copy(apk, final)
        print('PRONTO: %s (%d MB) · versão %s · commit %s' % (final, os.path.getsize(final) // 2 ** 20, n, commit[:8]))
    finally:
        if d:
            subprocess.run([f['git'], '-C', RAIZ, 'worktree', 'remove', '--force', d], capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    try:
        main()
    except Para as e:
        print('\nPAROU: %s' % e)
        sys.exit(2)
