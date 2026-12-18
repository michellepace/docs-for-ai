#!/bin/bash
set -euo pipefail
[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0
cd "$CLAUDE_PROJECT_DIR"

# Skills read collections via this path
mkdir -p ~/.claude && ln -sfn "$CLAUDE_PROJECT_DIR" ~/.claude/docs-for-ai

# Claude sees stdout, so reserve it for warnings
exec 3>&1 1>&2
warn() { echo "⚠️ $*" >&3; }

# Cloud's uv can't self-update
uv_floor=$(sed -nE 's/^required-version *= *">= *([0-9.]+)".*/\1/p' pyproject.toml)
uv_now=$(uv --version | awk '{print $2}')
if [ -n "$uv_floor" ] && [ "$(printf '%s\n' "$uv_floor" "$uv_now" | sort -V | head -1)" != "$uv_floor" ]; then
  curl -LsSf "https://github.com/astral-sh/uv/releases/download/$uv_floor/uv-installer.sh" | UV_NO_MODIFY_PATH=1 sh \
    || warn "uv $uv_floor not installed; using $uv_now"
fi

{ uv sync && uv run pre-commit install; } || warn "uv sync or pre-commit install failed"

# For /ask-docs
uvx --from yq xq --version >/dev/null || warn "yq not cached for /ask-docs"

# Cloud doesn't add or install plugins
settings=.claude/settings.json
jq -r '.extraKnownMarketplaces // {} | .[].source.repo' "$settings" \
  | while read -r repo; do
    claude plugin marketplace add "$repo" --scope project || warn "marketplace not added: $repo"
  done
jq -r '.enabledPlugins // {} | to_entries[] | select(.value == true) | .key' "$settings" \
  | while read -r plugin; do
    claude plugin install "$plugin" --scope project || warn "plugin not installed: $plugin"
  done

# Not in the image
command -v playwright-cli >/dev/null \
  || npm install -g @playwright/cli@latest || warn "playwright-cli not installed"
