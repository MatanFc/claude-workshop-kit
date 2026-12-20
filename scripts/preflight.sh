#!/usr/bin/env bash
# Check that this computer is ready for the workshop. Run it before the day:
#   bash scripts/preflight.sh

ok=0
check() {
    if command -v "$1" >/dev/null 2>&1; then
        printf '  OK       %-8s %s\n' "$1" "$("$1" --version 2>&1 | head -1)"
    else
        printf '  MISSING  %-8s %s\n' "$1" "$2"
        ok=1
    fi
}

echo "Workshop preflight on $(uname -s)"
check claude  "install: https://code.claude.com/docs/en/setup"
check git     "macOS: xcode-select --install"
check cc      "macOS: xcode-select --install   Linux/WSL: sudo apt install build-essential"
check make    "macOS: xcode-select --install   Linux/WSL: sudo apt install build-essential"
check python3 "macOS: xcode-select --install   Linux/WSL: sudo apt install python3"

if command -v cc >/dev/null 2>&1; then
    tmp="$(mktemp -d)"
    printf 'int main(void){return 0;}\n' > "$tmp/t.c"
    if cc -std=c11 -fsanitize=address,undefined -o "$tmp/t" "$tmp/t.c" 2>/dev/null && "$tmp/t"; then
        echo "  OK       sanitizers (AddressSanitizer + UBSan) work"
    else
        echo "  PROBLEM  cc can't build with -fsanitize=address,undefined"
        ok=1
    fi
    rm -rf "$tmp"
fi

case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) echo "  PROBLEM  Windows shell detected: use WSL (Ubuntu) for this workshop"; ok=1 ;;
esac

if [ "$ok" -eq 0 ]; then
    echo "All set. Last step: run 'claude' once and sign in with your Claude Pro account."
else
    echo "Fix the items above before the workshop."
fi
exit "$ok"
