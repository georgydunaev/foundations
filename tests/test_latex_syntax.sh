#!/bin/bash
# One-pass syntax check of explicit master documents; never publishes PDFs.
set -u

if ! command -v pdflatex >/dev/null 2>&1; then
    echo 'LaTeX validation failed: pdflatex is not on PATH.' >&2
    exit 127
fi

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd) || exit 1
if [ "$#" -eq 0 ]; then
    set -- "$script_dir/../001_foundations.tex"
fi
scratch=$(mktemp -d) || exit 1
trap 'rm -rf -- "$scratch"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

index=0
for master in "$@"; do
    if [ ! -f "$master" ]; then
        echo "LaTeX validation failed: missing master document: $master" >&2
        exit 2
    fi
    master_dir=$(cd -- "$(dirname -- "$master")" && pwd) || exit 1
    master_name=$(basename -- "$master") || exit 1
    index=$((index + 1))
    output="$scratch/$index"
    mkdir -- "$output" || exit 1
    echo "Checking $master_dir/$master_name"
    # Resolve relative inputs from the master directory, with all outputs in scratch.
    (cd -- "$master_dir" && pdflatex -interaction=nonstopmode -halt-on-error \
        "-output-directory=$output" "./$master_name")
    status=$?
    if [ "$status" -ne 0 ]; then
        echo "LaTeX validation failed ($status): $master" >&2
        exit "$status"
    fi
done

echo 'All requested master documents passed one-pass LaTeX validation.'
