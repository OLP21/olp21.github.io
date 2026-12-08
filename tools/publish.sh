#!/bin/sh
# Bump the CSS/JS version (so phones don't keep an old cached style), commit and push to GitHub Pages.
cd "$(dirname "$0")/.." || exit 1
V=$(date +%Y%m%d%H%M)
sed -i '' -E "s#style.css(\?v=[0-9]+)?\"#style.css?v=$V\"#; s#bg.js(\?v=[0-9]+)?\"#bg.js?v=$V\"#" index.html
git add -A && git commit -q -m "${1:-Update site}" && git push -q && echo "Published v$V"
