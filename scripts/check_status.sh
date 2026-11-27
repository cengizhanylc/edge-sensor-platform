
#!/usr/bin/env bash

set -euo pipefail

SERVICES=(
    "sensor-api.service"
    "sensor-collector.service"
)

for service in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$service"; then
        printf '[AKTİF] %s\n' "$service"
    else
        printf '[DURDU] %s\n' "$service"
    fi
done
