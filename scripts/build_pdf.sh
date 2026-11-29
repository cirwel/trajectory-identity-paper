#!/usr/bin/env bash
# Build a PDF from the markdown source.
#
# Default: builds TRAJECTORY_IDENTITY_PAPER.pdf (long form).
# Pass "workshop" as first arg to build the workshop variant instead.
#
# Requires: pandoc, xelatex (TeX Live or MacTeX).
# Run from the repo root: ./scripts/build_pdf.sh [workshop]

set -euo pipefail
cd "$(dirname "$0")/.."

VARIANT="${1:-long}"
case "${VARIANT}" in
  long)
    EDITION_LABEL="Preprint"
    INPUT=TRAJECTORY_IDENTITY_PAPER.md
    OUTPUT=TRAJECTORY_IDENTITY_PAPER.pdf
    ;;
  workshop)
    EDITION_LABEL="Workshop Draft"
    INPUT=TRAJECTORY_IDENTITY_WORKSHOP.md
    OUTPUT=TRAJECTORY_IDENTITY_WORKSHOP.pdf
    ;;
  *)
    echo "Usage: $0 [long|workshop]" >&2
    exit 2
    ;;
esac

TITLE=$(sed -n 's/^#[[:space:]][[:space:]]*//p' "${INPUT}" | head -n1)
if [ -z "${TITLE}" ]; then
  echo "ERROR: no '# <Title>' heading found in ${INPUT}." >&2
  exit 1
fi

# Read each manuscript version directly; the workshop remains a separate reading draft.
VERSION=$(sed -n 's/^\*\*Version:\*\*[[:space:]]*//p' "${INPUT}" | head -n1)
if [ -z "${VERSION}" ]; then
  echo "ERROR: no '**Version:**' line found in ${INPUT}; refusing to stamp an archive version." >&2
  exit 1
fi
DOI=$(awk -F'"' '/^doi:/ {print $2; exit}' CITATION.cff)

# Read the cover date from the manuscript's own front matter rather than hardcoding it.
DATE=$(sed -n 's/^\*\*Date:\*\*[[:space:]]*//p' "${INPUT}" | head -n1)
if [ -z "${DATE}" ]; then
  echo "ERROR: no '**Date:**' line found in ${INPUT}; refusing to stamp a guessed cover date." >&2
  exit 1
fi

mkdir -p .scratch
BUILD_DIR=$(mktemp -d .scratch/pdf-build.XXXXXX)
trap 'rm -rf "${BUILD_DIR}"' EXIT

# Strip the top-level H1 heading from the body copy so Pandoc renders the title
# once in the cover block rather than repeating it immediately above Version.
awk 'NR==1 && /^# / {next} {print}' "${INPUT}" > "${BUILD_DIR}/input.md"

echo "Building ${OUTPUT} from ${INPUT} (version ${VERSION}, date ${DATE}, DOI ${DOI})..."

if pandoc "${BUILD_DIR}/input.md" \
  --pdf-engine=xelatex \
  --from=markdown+tex_math_dollars+pipe_tables+raw_tex \
  -V geometry:margin=0.9in \
  -V mainfont="Helvetica" \
  -V monofont="Menlo" \
  -V fontsize=10pt \
  -V colorlinks=true \
  -V linkcolor=blue \
  -V urlcolor=blue \
  -V toc \
  -V toc-depth=2 \
  -V header-includes='\setlength{\emergencystretch}{3em}' \
  --metadata title="${TITLE}" \
  --metadata author="Kenny Wang (CIRWEL Systems)" \
  --metadata date="${DATE} — ${EDITION_LABEL} v${VERSION} — Concept DOI ${DOI}" \
  -o "${BUILD_DIR}/output.pdf" > "${BUILD_DIR}/build.log" 2>&1; then
  :
else
  status=$?
  cat "${BUILD_DIR}/build.log" >&2
  echo "ERROR: PDF build failed; ${OUTPUT} was not replaced." >&2
  exit "${status}"
fi

if grep -Ei 'could not represent|missing character:' "${BUILD_DIR}/build.log" >&2; then
  echo "ERROR: unrepresentable or missing characters above — fix before distributing." >&2
  exit 1
fi

[ -s "${BUILD_DIR}/output.pdf" ] || { echo "ERROR: empty PDF output." >&2; exit 1; }
mv "${BUILD_DIR}/output.pdf" "${OUTPUT}"
echo "Built ${OUTPUT} ($(du -h "${OUTPUT}" | awk '{print $1}'))"
