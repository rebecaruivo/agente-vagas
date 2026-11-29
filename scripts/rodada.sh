#!/usr/bin/env bash
# Roda uma rodada automática de busca de vagas com o opencode (macOS/Linux).
# Uso manual:   ./scripts/rodada.sh
# Agendar (cron, dias úteis às 7h):  crontab -e  e adicione:
#   0 7 * * 1-5 /CAMINHO/inscricao-vagas/scripts/rodada.sh >> /CAMINHO/inscricao-vagas/candidaturas/relatorios/cron.log 2>&1
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p candidaturas/relatorios
export OPENCODE_ENABLE_EXA=true   # habilita a busca web em modelos fora do OpenCode Zen
opencode run --command rodada-auto "rodada agendada $(date '+%Y-%m-%d %H:%M')"
