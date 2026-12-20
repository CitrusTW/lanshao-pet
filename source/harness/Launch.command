#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
xcrun --find swift >/dev/null || { echo 'Install Xcode Command Line Tools first: xcode-select --install'; exit 1; }
sheet="$PWD/spritesheet.png"
[[ -f "$sheet" ]] || sheet="$PWD/../../pet/spritesheet.png"
[[ -f "$sheet" ]] || { echo 'Missing spritesheet.png'; exit 1; }
if [[ "${1:-}" == --preview ]]; then
  exec /usr/bin/swift "$PWD/Pet.swift" "$sheet" --preview
fi
patch=$(mktemp -d)
trap 'rm -f "$patch/lanshao.yml"; rmdir "$patch"' EXIT
escaped=${PWD//\'/\'\'}
printf "%s\n" "- insert:" "    - id: lanshao" "      name: '$escaped/index.js'" > "$patch/lanshao.yml"
if command -v dsh >/dev/null; then
  dsh web --patch "$patch/lanshao.yml" "$@"
else
  command -v npx >/dev/null || { echo 'Install Node.js with npm first.'; exit 1; }
  npx --package=node@24.22.3 --package=@deepseek-ai/dsh@0.3.0-rc.4 dsh web --patch "$patch/lanshao.yml" "$@"
fi
