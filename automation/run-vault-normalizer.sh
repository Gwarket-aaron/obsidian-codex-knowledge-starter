#!/usr/bin/env bash
set -eu

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
VAULT_ROOT="${VAULT_ROOT:-$(dirname "$SCRIPT_DIR")}"
SOURCE="${1:-}"
SLUG="${2:-}"

if [ -z "$SOURCE" ]; then
  echo '{"status":"error","error":"Usage: bash automation/run-vault-normalizer.sh <source> [slug]"}' >&2
  exit 2
fi

RUNTIME_PYTHON="$VAULT_ROOT/.vault-runtime/bin/python"
PYTHON_BIN=""

if [ -n "${VAULT_PYTHON:-}" ] && [ -x "$VAULT_PYTHON" ]; then
  PYTHON_BIN="$VAULT_PYTHON"
elif [ -x "$RUNTIME_PYTHON" ]; then
  PYTHON_BIN="$RUNTIME_PYTHON"
elif command -v python3 >/dev/null 2>&1; then
  PYTHON_BIN="$(command -v python3)"
elif command -v python >/dev/null 2>&1; then
  PYTHON_BIN="$(command -v python)"
else
  echo '{"status":"error","error":"Python 3 was not found. Install Python 3.11 or newer, then retry."}' >&2
  exit 1
fi

if ! "$PYTHON_BIN" -c 'import sys; assert sys.version_info >= (3, 11); import pypdf, docx, pptx, openpyxl' >/dev/null 2>&1; then
  "$PYTHON_BIN" "$SCRIPT_DIR/bootstrap-vault-runtime.py" --vault-root "$VAULT_ROOT"
  PYTHON_BIN="$RUNTIME_PYTHON"
fi

if [ -n "$SLUG" ]; then
  exec "$PYTHON_BIN" "$SCRIPT_DIR/normalize-vault-source.py" "$SOURCE" --vault-root "$VAULT_ROOT" --slug "$SLUG"
fi
exec "$PYTHON_BIN" "$SCRIPT_DIR/normalize-vault-source.py" "$SOURCE" --vault-root "$VAULT_ROOT"
