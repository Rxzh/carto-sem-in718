#!/bin/sh
# Print "sha256-prefix path" for every published file, to compare with the artifact file listing (Artifact list, scope files).
cd "$(dirname "$0")/.." && find . -type f ! -path './.git/*' ! -path './tools/*' ! -name '.*' ! -name 'README.md' ! -name 'CITATION.cff' \
  -exec shasum -a 256 {} + | awk '{print substr($1,1,32), substr($2,3)}' | sort -k2
