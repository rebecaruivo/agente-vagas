# Roda uma rodada automática de busca de vagas com o opencode (Windows).
# Uso manual:  powershell -ExecutionPolicy Bypass -File .\scripts\rodada.ps1
# Agendar (dias úteis às 7h), rode uma vez no PowerShell:
#   $acao = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-ExecutionPolicy Bypass -File `"$PWD\scripts\rodada.ps1`""
#   $quando = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At 7am
#   Register-ScheduledTask -TaskName "Busca de vagas" -Action $acao -Trigger $quando
Set-Location (Join-Path $PSScriptRoot "..")
New-Item -ItemType Directory -Force -Path "candidaturas\relatorios" | Out-Null
$env:OPENCODE_ENABLE_EXA = "true"   # habilita a busca web em modelos fora do OpenCode Zen
$agora = Get-Date -Format "yyyy-MM-dd HH:mm"
opencode run --command rodada-auto "rodada agendada $agora"
