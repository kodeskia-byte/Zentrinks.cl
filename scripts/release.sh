#!/usr/bin/env bash
# Comando de release / pre-deploy (Render, Heroku, etc.)
set -euo pipefail
export FLASK_APP="${FLASK_APP:-run.py}"
flask db upgrade
echo "Migrations applied."
