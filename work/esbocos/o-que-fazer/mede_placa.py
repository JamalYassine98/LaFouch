# QUANTO DA PLACA ESTÁ OCUPADO AGORA, E POR QUEM (dono 02/01 11:18). Só lê. A saída vai só a central/resultados/mede-placa.log: os programas abertos no PC são dele, e não vão ao projeto.
import os, subprocess, pathlib, sys
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
PS = r"""$n=@{}; Get-CimInstance Win32_Process | % { $n[[string]$_.ProcessId]=$_.Name + ' ' + ([regex]::Match([string]$_.CommandLine,'--port \d+|[\w-]+\.pyw?').Value) }
(Get-Counter '\GPU Process Memory(*)\Dedicated Usage').CounterSamples | ? { $_.CookedValue -gt 5MB } | % { $p=[regex]::Match($_.InstanceName,'pid_(\d+)').Groups[1].Value; '{0,6:N0} MB  {1}' -f ($_.CookedValue/1MB), $n[$p] } | sort -Descending"""
r = lambda *c: subprocess.run(c, capture_output=True, text=True, timeout=60, errors='replace').stdout
with open(os.path.join(casa.pc_central(), 'resultados', 'mede-placa.log'), 'w', encoding='utf-8') as f:
    f.write(r('nvidia-smi', '--query-gpu=memory.total,memory.used,memory.free,utilization.gpu', '--format=csv') + '\n' + r('powershell.exe', '-NoProfile', '-Command', PS) + '\nfim\n')
print('feito')
