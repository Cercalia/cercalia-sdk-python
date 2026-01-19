#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${PYPI_TOKEN:-}" ]]; then
  echo "PYPI_TOKEN is not set." >&2
  exit 1
fi

tag_arg="${1:-}"

if [[ -n "$tag_arg" ]]; then
  tag="$tag_arg"
else
  tag="$(git describe --tags --exact-match 2>/dev/null || true)"
fi

version=$(python - <<'PY'
import pathlib
import tomllib

pyproject = pathlib.Path("pyproject.toml").read_text(encoding="utf-8")
print(tomllib.loads(pyproject)["project"]["version"])
PY
)

if [[ -n "$tag" && "$tag" != "v${version}" ]]; then
  echo "Tag $tag does not match project version v${version}." >&2
  exit 1
fi

python -m pip install --upgrade pip build twine

workdir=$(mktemp -d)
cleanup() {
  rm -rf "$workdir"
}
trap cleanup EXIT

rsync -a . "$workdir" \
  --exclude ".git" \
  --exclude "venv" \
  --exclude "dist" \
  --exclude "cercalia_sdk.egg-info"

(
  cd "$workdir"
  rm -rf dist/
  python -m build
  python -m twine check dist/*
  python -m twine upload dist/* -u __token__ -p "$PYPI_TOKEN"
)
