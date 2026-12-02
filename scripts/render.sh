#!/usr/bin/env bash
# Renders the spec: every PlantUML source under docs/ to an SVG beside it, then StrictDoc's HTML
# into output/html, then checks the rules StrictDoc can't (scripts/check_spec.py). CI runs this
# same script. Needs java (17+), curl and uv; the tool versions are
# pinned here and nowhere else.
set -euo pipefail

STRICTDOC_VERSION=0.32.4
# StrictDoc's tree-sitter dependency has no wheel for newer Pythons yet.
STRICTDOC_PYTHON=3.12
PLANTUML_VERSION=1.2026.10
PLANTUML_SHA256=e9bc9e6b2eb715e8c0c929f3dcb5fc1923be13f37599b09c293c66d354e88686

root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"

jar=".cache/plantuml-$PLANTUML_VERSION.jar"
if [[ ! -f $jar ]]; then
  mkdir -p .cache
  curl -fsSL -o "$jar.part" \
    "https://github.com/plantuml/plantuml/releases/download/v$PLANTUML_VERSION/plantuml-$PLANTUML_VERSION.jar"
  echo "$PLANTUML_SHA256  $jar.part" | sha256sum --check --quiet
  mv "$jar.part" "$jar"
fi

mapfile -t diagrams < <(find docs -name '*.puml' | sort)
if ((${#diagrams[@]})); then
  # -failfast2 checks every file's syntax before rendering any.
  java -Djava.awt.headless=true -jar "$jar" -tsvg -failfast2 "${diagrams[@]}"
fi

uvx --python "$STRICTDOC_PYTHON" --from "strictdoc==$STRICTDOC_VERSION" \
  strictdoc export --formats html,json --output-dir output .
python3 scripts/check_spec.py output/json/index.json
echo "Rendered: $root/output/html/index.html"
