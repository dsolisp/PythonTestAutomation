#!/usr/bin/env bash
# setup_env.sh
# Sync locked dependencies with uv (Python >= 3.13) into .venv
set -euo pipefail

if ! command -v uv >/dev/null 2>&1; then
  echo "[ERROR] uv is required. Install: https://docs.astral.sh/uv/getting-started/installation/"
  exit 1
fi

echo "[SETUP] Syncing dependencies with uv (frozen lockfile)..."
uv sync --frozen

echo "[SETUP] Environment ready."
echo "        Activate: source .venv/bin/activate"
echo "        Or run:   uv run pytest"
