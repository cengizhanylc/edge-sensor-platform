
#!/usr/bin/env bash

set -euo pipefail

API_URL="http://127.0.0.1:8000/api/health"

if curl --fail --silent --show-error --max-time 5 "$API_URL"; then
    printf '\nAPI erişilebilir.\n'
else
    printf '\nAPI erişilemiyor.\n' >&2
    exit 1
fi
