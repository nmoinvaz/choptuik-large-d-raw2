#!/bin/bash
# Copy the raw files b3_chain_check.py names out of origin/main, without touching the shared clone's checkout.
O=$(cd "$(dirname "$0")" && pwd); W=${W:-~/Worktrees/choptuik-large-d/checks2-run}
RAW=${RAW:-~/Source/choptuik-large-d-raw}; OUT=$O/../in/raw_chain; mkdir -p "$OUT"
cd "$W/solver/proof"
{ grep -ohE 'I364[-_][A-Za-z0-9_-]+/[A-Za-z0-9_./-]+\.jsonl?' b3_chain_map.csv b3_chain_map.py b3_chain_check.py
  echo I364-b7m3-cx-sprite/b8/lc_lip_1.5e-9_L82.jsonl
  for f in lc_arc82.jsonl lip82.json; do echo "I364-j1close3-sprite/jarc/$f"; done
  for f in chi_M3_u0.00855.json kframe_V_ref_M3.json; do echo "I364-b7m3-rev-sprite/$f"; done
  for f in lc_M3_L82_2e-9.jsonl lip_M3_L82_2e-9.json; do echo "I364-jarc-sprite/$f"; done
} | sort -u | while read -r p; do
  mkdir -p "$OUT/$(dirname "$p")"
  git -C "$RAW" show "origin/main:$p" > "$OUT/$p" 2>/dev/null || { mv "$OUT/$p" "$OUT/$p.missing"; echo "not in origin/main: $p"; }
done
fd -t f . "$OUT" | wc -l; du -sh "$OUT"
