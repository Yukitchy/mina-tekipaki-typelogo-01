#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: zsh tools/gen.sh <番号> [追加指示]。案の中身は tools/concepts.tsv
cd ~/mina-tekipaki-typelogo-01
n=$1; desc=$(grep "^$n	" tools/concepts.tsv | cut -f3)
P="BRIEF: You are designing the English TYPE LOGO (wordmark only) for 'tekipaki' (Japanese for 'briskly, efficiently'), a personal task cockpit web app where one person sees every running job in one ledger and clears them quickly. The app's world is a calm newspaper / proof-sheet look: warm paper #F1EFEA, black ink #111111, and a single red accent #D7261E. The app icon (already decided, NOT part of this image) is a white sticky-note mascot with a red headband slamming a red check stamp — this wordmark will sit to its right.
TASK: Use your built-in image generation tool to create ONE wide landscape image with a TRANSPARENT background (or pure flat white if transparency is impossible) and save it as gen/$n.png.
CONTENT: ONLY the word  tekipaki  — exactly 8 lowercase latin letters t-e-k-i-p-a-k-i, in this order, spelled correctly, nothing missing, nothing doubled, no capital letters. Centered, large, one line, generous empty margin around it. No other text, no tagline, no mascot, no icon, no frame unless the DESIGN line asks for one.
Colors allowed: black #111111, red #D7261E (and white only where the DESIGN line says). No gradients, no shadows, no 3D, no glossy look. Flat vector logo.
DESIGN: $desc
$2"
codex exec --skip-git-repo-check --sandbox workspace-write "$P" < /dev/null > gen/$n.log 2>&1
ls -la gen/$n.png
