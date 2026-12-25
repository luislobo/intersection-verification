#!/usr/bin/env bash
# Isolated Linux x64 pilot. Use the lesson's pinned Lean and TLC installations.
set -euo pipefail
cd "$(dirname "$0")/.."
: "${TLA2TOOLS_JAR:?Set TLA2TOOLS_JAR to the lesson 1.7.4 JAR}"
[[ "$(uname -sm)" == "Linux x86_64" ]] || { echo "Expected Linux x64" >&2; exit 1; }
node -e 'const [a,b] = process.versions.node.split(".").map(Number)
if (!(a === 22 && b >= 18 || a === 24 && b >= 3 || a > 24)) process.exit(1)'
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export PDD_KIT_TOOLS_HOME="$work/tools"
jar="$PDD_KIT_TOOLS_HOME/tla2tools/1.7.4/tla2tools.jar"
mkdir -p "$(dirname "$jar")"
cp "$TLA2TOOLS_JAR" "$jar"
if [[ -n "${PDD_KIT_ARCHIVE:-}" ]]; then
  cp "$PDD_KIT_ARCHIVE" "$work/kit.tgz"
else
  curl --connect-timeout 15 --max-time 120 --fail --silent --show-error --location --retry 3 \
    https://github.com/githubnext/pdd-kit/releases/download/0.0.18/pdd-kit-0.0.18-linux-x64.tar.gz \
    --output "$work/kit.tgz"
fi
{
  echo "82ecfc74ba3dcd7a1a16b5e2089b232ff1e4b1202c220049e3630b3a4697acf0  $work/kit.tgz"
  echo "936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88  $jar"
} | sha256sum --check >&2
tar -xzf "$work/kit.tgz" -C "$work"
(cd "$work/pdd-kit" && npm ci --ignore-scripts --omit=dev --no-audit --no-fund) >&2
python3 -m venv "$work/venv"
"$work/venv/bin/python" -m pip install --no-deps \
  'git+https://github.com/luislobo/conformance.git@3d65c678243ebf1dcf9400d9263687bfb782da33' >&2
export PATH="$work/pdd-kit/packages/core/bin:$work/venv/bin:$PATH"
rule=intersection.departure-identity
conformance doctor --rule "$rule" >&2
python3 -B -m unittest discover -s tests -p test_specification.py -v >&2
# Publish the receipt before report or cleanup. Pipefail propagates verification errors.
conformance verify --rule "$rule" --strict-details --json | tee "$work/result.json"
conformance report "$work/result.json" --rule "$rule" --strict-details >&2
