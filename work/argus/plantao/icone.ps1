# ARGUS · o ícone do plantão ao lado do relógio do Windows (Fase A5, aprovada 02/12 00:59). Liga o Argus no Ubuntu (WSL) escondido
# (salvo em UTF-8 COM BOM: o PowerShell 5.1 do Windows lê sem BOM como outra codificação e os acentos do menu saem errados)
# e dá ao dono: Pausar · Pausar por 1 hora · Continuar · Conferir o app agora · Abrir a caixa · Desligar o Argus.
# Pausar só escreve a pausa na caixa: o olho termina o item que está fazendo e para; Continuar retoma de onde parou.
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$Caixa = 'D:\Argus\caixa'   # no D: o C do dono é apertado e os relatórios têm fotos e vídeos
$Pausa = Join-Path $Caixa 'pausa.json'
$Estado = Join-Path $Caixa 'estado.json'
New-Item -ItemType Directory -Force -Path (Join-Path $Caixa 'pedidos') | Out-Null

function Liga-Argus {
  # o laço do plantão no Ubuntu, sem janela, preso a este wsl.exe escondido (assim o Windows não desliga o Ubuntu com ele trabalhando);
  # se já estiver rodando, não abre outro
  Start-Process -WindowStyle Hidden -FilePath 'wsl.exe' -ArgumentList '-d','Ubuntu','--','bash','-lc','pgrep -f "plantao/plantao.py" >/dev/null || (cd ~/lafouch && exec ~/.argus/venv/bin/python work/argus/plantao/plantao.py >> ~/.argus/plantao.log 2>&1)'
}
function Estado-Texto {
  if (Test-Path $Pausa) { return 'Argus: pausado' }
  try { $e = Get-Content $Estado -Raw | ConvertFrom-Json } catch { return 'Argus: ligando…' }
  if ($e.fazendo) { return "Argus: conferindo $($e.fazendo.setor) ($($e.fazendo.modo))" }
  if ((Get-Date).ToUniversalTime() - ([DateTimeOffset]::FromUnixTimeSeconds([int64]$e.vivo)).UtcDateTime -gt [TimeSpan]::FromMinutes(2)) { return 'Argus: parado (sem sinal)' }
  return 'Argus: de plantão, esperando pedidos'
}

$icone = New-Object System.Windows.Forms.NotifyIcon
$icone.Icon = [System.Drawing.SystemIcons]::Shield
$icone.Visible = $true
$menu = New-Object System.Windows.Forms.ContextMenuStrip
$titulo = $menu.Items.Add('Argus'); $titulo.Enabled = $false
$menu.Items.Add('-') | Out-Null
$menu.Items.Add('Pausar').add_Click({ '{"desde": ' + [DateTimeOffset]::UtcNow.ToUnixTimeSeconds() + ', "ate": null}' | Set-Content -Encoding ascii $Pausa })
$menu.Items.Add('Pausar por 1 hora').add_Click({ $t = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds(); '{"desde": ' + $t + ', "ate": ' + ($t + 3600) + '}' | Set-Content -Encoding ascii $Pausa })
$menu.Items.Add('Continuar').add_Click({ Remove-Item -Force -ErrorAction SilentlyContinue $Pausa; Liga-Argus })
$menu.Items.Add('-') | Out-Null
$menu.Items.Add('Conferir o app agora (rápida)').add_Click({
  $id = 'dono-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
  '{"id": "' + $id + '", "setor": "app", "modo": "rapida", "pedido_por": "dono (ícone)"}' | Set-Content -Encoding utf8 (Join-Path $Caixa "pedidos\$id.json") })
$menu.Items.Add('Abrir a caixa (pedidos e resultados)').add_Click({ Start-Process explorer.exe $Caixa })
$menu.Items.Add('-') | Out-Null
$menu.Items.Add('Desligar o Argus').add_Click({
  Start-Process -WindowStyle Hidden -FilePath 'wsl.exe' -ArgumentList '-d','Ubuntu','--','bash','-lc','pkill -f plantao/plantao.py'
  $icone.Visible = $false; [System.Windows.Forms.Application]::Exit() })
$icone.ContextMenuStrip = $menu
$relogio = New-Object System.Windows.Forms.Timer; $relogio.Interval = 5000
$relogio.add_Tick({ $t = Estado-Texto; $icone.Text = $t.Substring(0, [Math]::Min(63, $t.Length)); $titulo.Text = $t })
$relogio.Start()
Liga-Argus
[System.Windows.Forms.Application]::Run()
