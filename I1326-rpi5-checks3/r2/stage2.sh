S=/home/nathan/Source/out-checks3/stage
get(){ # clone dest paths...
  local c=$1 d=$2; shift 2
  git -C "$c" ls-tree -r origin/main -- "$@" > "$S/list.txt" || return 1
  awk '{print $3}' "$S/list.txt" | timeout 900 git -C "$c" -c fetch.negotiationAlgorithm=noop fetch -q origin --no-tags --no-write-fetch-head --recurse-submodules=no --filter=blob:none --stdin || return 1
  while IFS=$'\t' read -r meta path; do
    set -- $meta; mkdir -p "$d/$(dirname "$path")"; git -C "$c" show "$3" > "$d/$path" || return 1
  done < "$S/list.txt"
  echo "$(wc -l < "$S/list.txt") files from $c"
}
timeout 300 git -C /home/nathan/Source/choptuik-large-d-raw2 fetch -q origin 2>&1 | tail -2
get /home/nathan/Source/choptuik-large-d-raw2 $S/choptuik-large-d-raw2 I1326-tones-dh170/states I1335-oldpuzzle-mm5/in I1332-horizon/st/lift1231_D5.0000_M96.npz
echo "stage2 exit $?"
