#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "$(uname -s)-$(uname -m)" in Darwin-arm64) target=macos-arm64;; Darwin-x86_64) target=macos-x64;; *) exit 2;; esac
mode=${1:-online}
case "$mode" in online|offline) ;; *) exit 2;; esac
mkdir -p .runtime .tools/cache/runtime
IFS='|' read -r name url hash < "runtime.$target.manifest"
file=".tools/cache/runtime/$name"
if [ ! -f "$file" ]; then
 [ "$mode" = online ] || { echo 'Missing Python archive'; exit 1; }
 curl --proto '=https' --proto-redir '=https' -fsSL "$url" -o "$file"
fi
printf '%s  %s\n' "$hash" "$file" | shasum -a 256 -c -
if [ ! -x .tools/python/bin/python3 ]; then tar -xzf "$file" -C .tools; fi
.tools/python/bin/python3 -I scripts/install.py "$mode"
