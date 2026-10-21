#!/usr/bin/env bash
#
# run_tests.sh — verify every Tier 1 ("Explained") topic across all languages.
#
# A topic is Tier 1 if its main.py carries a greppable `PATTERN:` field (see
# TEACHING_TEMPLATE.md). For each such topic this runs the self-tests in main.py,
# main.cpp, and main.java. Each file prints "...: all asserts passed" on success
# and raises/aborts on failure.
#
# Languages whose toolchain is absent are skipped (reported as SKIP), so the
# script stays portable. Python is the source of truth; the ports are a bonus.
#
# Usage:
#   ./run_tests.sh            # all available languages
#   ./run_tests.sh --py       # Python only (fast, dependency-light)
#   ./run_tests.sh <path>     # restrict to topics under <path>, e.g. 3-arrays
#
set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY_ONLY=0
SCOPE="."

for arg in "$@"; do
  case "$arg" in
    --py) PY_ONLY=1 ;;
    *) SCOPE="$arg" ;;
  esac
done

have() { command -v "$1" >/dev/null 2>&1; }
HAVE_CPP=0;  have c++   && HAVE_CPP=1
HAVE_JAVA=0; have javac && have java && HAVE_JAVA=1

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

pass=0; fail=0; skip=0
failed_topics=()

# Discover Tier 1 topics: main.py files that declare a PATTERN: field.
while IFS= read -r pyfile; do
  dir="$(dirname "$pyfile")"
  rel="${dir#"$ROOT"/}"

  # --- Python (source of truth) ---
  if out="$(cd "$dir" && python3 main.py 2>&1)"; then
    echo "PASS  py    $rel"; pass=$((pass+1))
  else
    echo "FAIL  py    $rel"; echo "$out" | sed 's/^/        /'
    fail=$((fail+1)); failed_topics+=("$rel [py]")
  fi

  [ "$PY_ONLY" -eq 1 ] && continue

  # --- C++ ---
  if [ -f "$dir/main.cpp" ]; then
    if [ "$HAVE_CPP" -eq 1 ]; then
      bin="$TMP/cpp_bin"
      if c++ -std=c++17 "$dir/main.cpp" -o "$bin" 2>"$TMP/cpp_err" && out="$("$bin" 2>&1)"; then
        echo "PASS  cpp   $rel"; pass=$((pass+1))
      else
        echo "FAIL  cpp   $rel"; cat "$TMP/cpp_err" | sed 's/^/        /'
        fail=$((fail+1)); failed_topics+=("$rel [cpp]")
      fi
    else
      echo "SKIP  cpp   $rel (no c++ toolchain)"; skip=$((skip+1))
    fi
  fi

  # --- Java (asserts need -ea) ---
  if [ -f "$dir/main.java" ]; then
    if [ "$HAVE_JAVA" -eq 1 ]; then
      # The runnable class is the one declaring `public static void main`, not
      # necessarily the first class in the file (helper classes may come first).
      cls="$(awk '
        /class[ \t]+[A-Za-z_][A-Za-z0-9_]*/ {
          for (i = 1; i <= NF; i++) if ($i == "class") { c = $(i+1); sub(/[^A-Za-z0-9_].*/, "", c) }
        }
        /static[ \t]+void[ \t]+main/ { print c; exit }
      ' "$dir/main.java")"
      [ -z "$cls" ] && cls="$(grep -oE 'class[[:space:]]+[A-Za-z_][A-Za-z0-9_]*' "$dir/main.java" | head -1 | awk '{print $2}')"
      rm -rf "$TMP/java"; mkdir -p "$TMP/java"
      if javac -d "$TMP/java" "$dir/main.java" 2>"$TMP/java_err" && out="$(java -ea -cp "$TMP/java" "$cls" 2>&1)"; then
        echo "PASS  java  $rel"; pass=$((pass+1))
      else
        echo "FAIL  java  $rel"; cat "$TMP/java_err" | sed 's/^/        /'
        fail=$((fail+1)); failed_topics+=("$rel [java]")
      fi
    else
      echo "SKIP  java  $rel (no javac/java toolchain)"; skip=$((skip+1))
    fi
  fi
done < <(grep -rl "^PATTERN:" --include=main.py "$ROOT/$SCOPE" | sort)

echo
echo "----------------------------------------"
echo "passed: $pass   failed: $fail   skipped: $skip"
if [ "$fail" -gt 0 ]; then
  echo "failures:"
  printf '  - %s\n' "${failed_topics[@]}"
  exit 1
fi
echo "all Tier 1 self-tests passed"
