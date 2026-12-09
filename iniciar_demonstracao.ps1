# O modo de demonstracao (ADR 0033, decisoes de 02/12): a IA do jogo dirige (Ctrl+C) e o app trata essas voltas como
# se o piloto estivesse dirigindo, so no que se ve (o radio, o engenheiro, o app do jogo e as telas Ao vivo e Volta),
# e salva as capturas da tela para o TCC.
#
# Uso, na pasta do repositorio:   powershell -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1
#
# * O modo so vale neste processo e nos que ele abre (AT_DEMONSTRACAO=1); nada vai para nenhuma configuracao.
# * Abre o backend do repositorio (porta 8000), o front (porta 5180) e a janela do app. Ao fechar a janela, a
#   demonstracao e encerrada (a linha do fim no registro) e o backend e o front sao fechados.
# * As gravacoes, os registros e as capturas ficam em data\demonstracao\ (fora do git e fora de data\recordings).
$ErrorActionPreference = 'Stop'
$repo = $PSScriptRoot
$python = Join-Path $repo '.venv\Scripts\python.exe'
$pasta = Join-Path $repo 'data\demonstracao'
$logs = Join-Path $pasta 'logs'
$marca = Get-Date -Format 'yyyy-MM-dd_HH-mm-ss'

function Test-Porta([int]$porta) {
    $c = Get-NetTCPConnection -LocalPort $porta -State Listen -ErrorAction SilentlyContinue
    return [bool]$c
}

if (-not (Test-Path $python)) { throw "Sem o Python do projeto em $python." }
foreach ($porta in 8000, 5180) {
    if (Test-Porta $porta) {
        Write-Host "PARADO: a porta $porta ja esta em uso (outro backend, o app instalado ou um front aberto)." -ForegroundColor Red
        Write-Host 'Feche o app e os processos de teste e rode de novo. Nada foi aberto.'
        exit 1
    }
}

New-Item -ItemType Directory -Force $logs | Out-Null
$env:AT_DEMONSTRACAO = '1'
$env:PYTHONIOENCODING = 'utf-8'

Write-Host 'Abrindo o backend da demonstracao (porta 8000)...'
$backend = Start-Process -FilePath $python -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList '-m', 'uvicorn', 'main:app', '--host', '127.0.0.1', '--port', '8000', '--app-dir', 'backend' `
    -RedirectStandardOutput (Join-Path $logs "backend_$marca.log") -RedirectStandardError (Join-Path $logs "backend_$marca.err.log")

Write-Host 'Abrindo o front (porta 5180)...'
$front = Start-Process -FilePath 'npm.cmd' -WorkingDirectory $repo -WindowStyle Hidden -PassThru `
    -ArgumentList '--prefix', 'frontend', 'run', 'dev', '--', '--port', '5180', '--strictPort' `
    -RedirectStandardOutput (Join-Path $logs "front_$marca.log") -RedirectStandardError (Join-Path $logs "front_$marca.err.log")

function Stop-Arvore($processo) {
    if ($processo -and -not $processo.HasExited) { & taskkill.exe /T /F /PID $processo.Id | Out-Null }
}

try {
    $pronto = $false
    foreach ($i in 1..180) {
        Start-Sleep -Seconds 1
        try {
            $saude = Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/health' -TimeoutSec 2
            if ($saude.status -eq 'ok') {
                if ($saude.demonstracao -ne $true) { throw 'O backend respondeu sem o modo de demonstracao.' }
                $pronto = $true
                break
            }
        } catch [System.Net.WebException] { }
        if ($backend.HasExited) { throw "O backend fechou ao abrir; veja $logs." }
    }
    if (-not $pronto) { throw "O backend nao respondeu em 3 minutos; veja $logs." }
    $estado = Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/demonstracao' -TimeoutSec 5
    Write-Host "Demonstracao ligada: $($estado.rotulo) (sessao $($estado.sessao))." -ForegroundColor Green
    Write-Host "Capturas em $($estado.capturas.pasta)"

    Write-Host 'Abrindo a janela do app. Feche a janela para encerrar a demonstracao.'
    $env:AT_DESKTOP_FRONTEND_URL = 'http://localhost:5180'
    $janela = Start-Process -FilePath 'npm.cmd' -WorkingDirectory (Join-Path $repo 'desktop') -PassThru -WindowStyle Hidden `
        -ArgumentList 'run', 'dev' `
        -RedirectStandardOutput (Join-Path $logs "janela_$marca.log") -RedirectStandardError (Join-Path $logs "janela_$marca.err.log")
    $janela.WaitForExit()
} finally {
    try {
        $fim = Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8000/api/demonstracao/encerrar' -TimeoutSec 10
        Write-Host "Demonstracao encerrada: $($fim.capturas.capturas) capturas, $($fim.voltas.Count) voltas."
    } catch {
        Write-Host 'O backend nao respondeu ao encerrar; a linha do fim fica pelo encerramento do processo.'
    }
    Stop-Arvore $front
    Stop-Arvore $backend
    Write-Host "Os logs estao em $logs."
}
