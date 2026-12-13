import subprocess, sys, time
porta, pasta, versao = sys.argv[1], sys.argv[2], sys.argv[3]
srv = subprocess.Popen([sys.executable, '-I', '-m', 'http.server', porta, '-d', pasta],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    time.sleep(2)
    r = subprocess.run([sys.executable, '/home/jamal/.stella/sessoes/argus/work/stella/robos/argus/motor/explorador.py',
                        'mapa-vivo', porta, versao], cwd='/home/jamal/.stella/sessoes/argus')
    print('rc=%d' % r.returncode)
finally:
    srv.terminate(); srv.wait()
sys.exit(r.returncode)
