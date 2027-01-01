#!/bin/bash
# The two bisect trees: multidouble 9.0.0 with one precision's `/` files taken from 8.2.0, and bis/9.0.0 patched to use it.
cd /Users/nathan/Source/out-msup/division || exit 2
R=$HOME/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f
for v in ddold:"dd dv" qdold:"qd qv"; do
    n=${v%%:*}
    mkdir -p "md900-$n" "v-$n"
    cp -R "$R/multidouble-9.0.0/." "md900-$n/"
    for f in ${v#*:}; do cp -f "$R/multidouble-8.2.0/src/$f.rs" "md900-$n/src/$f.rs"; done
    for x in src python Cargo.toml Cargo.lock pyproject.toml build.sh; do cp -R "../bis/9.0.0/$x" "v-$n/"; done
    printf '\n[patch.crates-io]\nmultidouble = { path = "../md900-%s" }\n' "$n" >> "v-$n/Cargo.toml"
done
