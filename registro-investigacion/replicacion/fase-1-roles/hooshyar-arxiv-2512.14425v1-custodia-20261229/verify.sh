#!/bin/sh
set -eu
root=$(git rev-parse --show-toplevel)
cd "$root"
sha256sum -c registro-investigacion/replicacion/fase-1-roles/hooshyar-arxiv-2512.14425v1-custodia-20261229/SHA256SUMS
pdfinfo ref/pub/SRC-0452_hooshyar-et-al-2025-arxiv-2512.14425v1.pdf | grep -E '^Pages:[[:space:]]+19$'
pdftotext -f 1 -l 1 -layout ref/pub/SRC-0452_hooshyar-et-al-2025-arxiv-2512.14425v1.pdf - | grep -F 'arXiv:2512.14425v1 [cs.DB] 16 Dec 2025'
