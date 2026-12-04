#!/usr/bin/env bash
# Creates a new short project:  bash tools/setup.sh <project_dir>
# Needs: node >= 22.6 (type stripping), python3 + numpy, ffmpeg, Playwright Chromium (one-time local setup: npm i playwright, or npx playwright install chromium if missing).
set -e
KIT="$(cd "$(dirname "$0")/.." && pwd)"; P="${1:?project dir}"
mkdir -p "$P/web/lib" "$P/work" "$P/stills" "$P/out"
cp "$KIT"/engine/*.js "$KIT"/engine/index.html "$P/web/"
cp "$KIT"/example/soldier/story.js "$P/web/story.js"        # starting point: rewrite for the new story
cp "$KIT"/example/soldier/audio.py "$P/audio.py"            # starting point: rewrite the cue table
cp "$KIT"/tools/*.mjs "$KIT"/tools/*.py "$P/" 2>/dev/null || true
# three.js r160 (module build), vendored in this skill at kit/vendor/three.module.js.
# OFFLINE RULE (26 Nov 2026): no npm, no git clone, no download. If the vendored
# file is missing, setup FAILS with a clear error instead of fetching anything.
if [ ! -f "$KIT/vendor/three.module.js" ]; then
  echo "ERROR: vendored three.js missing: $KIT/vendor/three.module.js" >&2
  echo "Restore it into kit/vendor/ (three.js r160 module build, MIT) and re-run setup. No network fetch is attempted." >&2
  exit 1
fi
cp "$KIT/vendor/three.module.js" "$P/web/lib/three.module.js"
# toon base: the Pen / head / face library from mromidev/claude-animated-shorts, vendored at kit/vendor/toon.ts.
# OFFLINE RULE (26 Nov 2026): if it is missing, setup FAILS — it is never fetched.
if [ ! -f "$KIT/vendor/toon.ts" ]; then
  echo "ERROR: vendored toon.ts missing: $KIT/vendor/toon.ts" >&2
  echo "Restore it into kit/vendor/ (mromidev/claude-animated-shorts templates/bridge/toon.ts, MIT) and re-run setup. No network fetch is attempted." >&2
  exit 1
fi
node -e "const m=require('node:module'),fs=require('fs');fs.writeFileSync('$P/web/toonbase.js',m.stripTypeScriptTypes(fs.readFileSync('$KIT/vendor/toon.ts','utf8'),{mode:'transform'}))" 2>/dev/null
cat "$P/web/toonbase.js" "$P/web/roman.js" > "$P/web/toon.js"
# playwright: use a global install if there is one; otherwise install locally.
# (VM replacement wipes the global install — 2 Dec 2026 it left a dangling
#  link and stalled Anandibai + Chess at 0 frames until playwright was
#  installed locally in each project. Never leave a dangling link.)
mkdir -p "$P/node_modules"
if [ ! -e "$P/node_modules/playwright" ]; then
  if [ -e "$(npm root -g)/playwright" ]; then
    ln -sf "$(npm root -g)/playwright" "$P/node_modules/playwright"
  else
    rm -f "$P/node_modules/playwright"
    (cd "$P" && npm i playwright@1.65.2 --no-audit --no-fund)
  fi
fi
echo "ready: $P   (after editing cast code run: cat web/toonbase.js web/roman.js > web/toon.js)"
