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
get /home/nathan/Source/choptuik-large-d-raw $S/choptuik-large-d-raw I184-macm3/lemma6a_M5_sub1e-18_phat.json I184-macm3/centre_passed.txt I103-macm3/A_M2_6a_M5_sub1e-18.json I363-r12-sprite
echo "stage3 exit $?"
