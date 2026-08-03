# Inicia SIRACTU (app.py) + un tunel publico de Cloudflare, y te deja lista
# la URL del webhook para pegar en Twilio -> Sandbox settings.
#
# Uso:
#   powershell -ExecutionPolicy Bypass -File iniciar_whatsapp.ps1
#
# Requiere: cloudflared.exe en %USERPROFILE% (se descarga una sola vez de
# https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe)

$ErrorActionPreference = "Stop"
$raiz = $PSScriptRoot
$python = "C:\Users\Usuario\AppData\Local\Programs\Python\Python312\python.exe"
$cloudflared = "$env:USERPROFILE\cloudflared.exe"
$pidFile = "$env:TEMP\siractu_pids.txt"

if (-not (Test-Path $cloudflared)) {
    Write-Host "No se encontro cloudflared.exe en $cloudflared" -ForegroundColor Red
    Write-Host "Descargalo con:"
    Write-Host '  Invoke-WebRequest -Uri "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe" -OutFile "$env:USERPROFILE\cloudflared.exe"'
    exit 1
}

Write-Host "Iniciando SIRACTU (app.py)..." -ForegroundColor Cyan
$appLog = "$env:TEMP\siractu_app.log"
$appErr = "$env:TEMP\siractu_app_err.log"
Remove-Item $appLog, $appErr -ErrorAction SilentlyContinue
$appProc = Start-Process -FilePath $python -ArgumentList "app.py" -WorkingDirectory $raiz `
    -RedirectStandardOutput $appLog -RedirectStandardError $appErr -WindowStyle Hidden -PassThru

$listo = $false
for ($i = 0; $i -lt 20; $i++) {
    Start-Sleep -Seconds 1
    if ((Get-Content $appLog -ErrorAction SilentlyContinue) -match "corriendo en") { $listo = $true; break }
}
if (-not $listo) {
    Write-Host "SIRACTU no arranco a tiempo. Revisa: $appErr" -ForegroundColor Red
    exit 1
}
Write-Host "SIRACTU corriendo (PID $($appProc.Id))." -ForegroundColor Green

Write-Host "Abriendo tunel publico con cloudflared..." -ForegroundColor Cyan
$tunnelErr = "$env:TEMP\cloudflared_err.log"
Remove-Item $tunnelErr -ErrorAction SilentlyContinue
$tunnelProc = Start-Process -FilePath $cloudflared -ArgumentList "tunnel --url http://localhost:5000" `
    -RedirectStandardError $tunnelErr -WindowStyle Hidden -PassThru

$url = $null
for ($i = 0; $i -lt 20; $i++) {
    Start-Sleep -Seconds 1
    $match = Select-String -Path $tunnelErr -Pattern "https://[a-z0-9\-]+\.trycloudflare\.com" -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($match) { $url = $match.Matches[0].Value; break }
}
if (-not $url) {
    Write-Host "El tunel no genero una URL a tiempo. Revisa: $tunnelErr" -ForegroundColor Red
    exit 1
}

$webhook = "$url/whatsapp"
"$($appProc.Id),$($tunnelProc.Id)" | Out-File -FilePath $pidFile -Encoding ascii
try { Set-Clipboard -Value $webhook } catch {}

Write-Host ""
Write-Host "========================================================" -ForegroundColor Yellow
Write-Host " SIRACTU listo (app PID $($appProc.Id), tunel PID $($tunnelProc.Id))"
Write-Host " URL del webhook (ya copiada al portapapeles si tu Windows lo permite):"
Write-Host " $webhook" -ForegroundColor Green
Write-Host ""
Write-Host " Pegala en Twilio -> Messaging -> Try it out -> Send a WhatsApp message"
Write-Host " -> pestana 'Sandbox settings' -> campo 'When a message comes in' -> Save."
Write-Host ""
Write-Host " Para apagar todo: .\detener_whatsapp.ps1"
Write-Host "========================================================" -ForegroundColor Yellow
