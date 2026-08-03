# Detiene los procesos que dejo corriendo iniciar_whatsapp.ps1 (app.py y
# el tunel de cloudflared).
#
# Uso: powershell -ExecutionPolicy Bypass -File detener_whatsapp.ps1

$pidFile = "$env:TEMP\siractu_pids.txt"

if (-not (Test-Path $pidFile)) {
    Write-Host "No hay nada registrado como iniciado por iniciar_whatsapp.ps1." -ForegroundColor Yellow
    exit 0
}

$ids = (Get-Content $pidFile) -split "," | ForEach-Object { [int]$_ }
foreach ($procId in $ids) {
    $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
    if ($proc) {
        Stop-Process -Id $procId -Force
        Write-Host "Detenido PID $procId ($($proc.ProcessName))." -ForegroundColor Green
    } else {
        Write-Host "PID $procId ya no estaba corriendo." -ForegroundColor DarkGray
    }
}

Remove-Item $pidFile -ErrorAction SilentlyContinue
Write-Host "Listo, todo apagado." -ForegroundColor Yellow
