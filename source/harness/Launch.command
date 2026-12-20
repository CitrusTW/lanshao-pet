#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
xcrun --find swift >/dev/null || { echo 'Install Xcode Command Line Tools first: xcode-select --install'; exit 1; }
sheet="$PWD/spritesheet.png"
[[ -f "$sheet" ]] || { echo 'Missing spritesheet.png'; exit 1; }
if [[ "${1:-}" == --preview || "${1:-}" == --check ]]; then
  exec /usr/bin/swift "$PWD/Pet.swift" "$sheet" "$1"
fi
if command -v dsh >/dev/null; then
  dsh web --patch "$PWD/local.patch.yml" "$@"
else
  command -v npx >/dev/null || { echo 'Install Node.js with npm first.'; exit 1; }
  npx --package=node@24.22.3 --package=@deepseek-ai/dsh@0.3.0-rc.4 dsh web --patch "$PWD/local.patch.yml" "$@"
fi
