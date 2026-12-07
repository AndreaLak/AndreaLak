#!/bin/sh
# Builds the live Pepitune scenes into ../docs/assets/scenes/ from the Pepitune repo (node_modules and source live there).
set -e
cd "$(dirname "$0")"
P="/Users/andrea/Desktop/MyProjects/project 2 - spotify"
NODE_PATH="$P/node_modules" "$P/node_modules/.bin/esbuild" entry.tsx --bundle --format=esm --splitting --minify \
  --outdir=../docs/assets/scenes --jsx=automatic --target=es2020 \
  --alias:@="$P" --alias:next/image=./next-image-shim.tsx \
  --define:process.env.NODE_ENV='"production"' --define:process.env.NEXT_PUBLIC_DEMO_MODE='"true"' \
  --tsconfig="$P/tsconfig.json" --legal-comments=none
cd "$P" && NODE_PATH="$P/node_modules" ./node_modules/.bin/tailwindcss -c "$OLDPWD/tailwind.config.js" -i app/globals.css -o "$OLDPWD/../docs/assets/scenes/scenes.css" --minify
# The site is served from /andrealacche11-crypto/, not the domain root: make the scenes' root paths relative.
cd "$OLDPWD" && sed -i '' -e 's|"/ne_110m_countries.geojson"|"../ne_110m_countries.geojson"|g' -e 's|"/pepitune-logo.png"|"../pepitune-logo.png"|g' ../docs/assets/scenes/*.js
