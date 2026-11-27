
#!/usr/bin/env bash

# Hata ve değişken kontrolü
set -euo pipefail

# API adresi ve veri gönderim aralığı
API_URL="http://127.0.0.1:8000/api/readings"
INTERVAL=5

# Log fonksiyonu
log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$1"
}

# -100 ile +100 arasında rastgele sıcaklık üretir
generate_temperature() {
    echo "$(( RANDOM % 201 - 100 ))"
}

# 0 ile 100 arasında rastgele nem üretir
generate_humidity() {
    echo "$(( RANDOM % 101 ))"
}

# Ölçümü API'ye gönderir
send_reading() {
    local temperature="$1"
    local humidity="$2"
    local http_code

    if http_code=$(curl \
        --silent \
        --show-error \
        --output /dev/null \
        --write-out '%{http_code}' \
        --max-time 5 \
        --header "Content-Type: application/json" \
        --data "{\"temperature\":$temperature,\"humidity\":$humidity}" \
        "$API_URL"); then

        if [[ "$http_code" == "201" ]]; then
            log "Veri API'ye gönderildi: Sicaklik=$temperature C, Nem=$humidity %"
        else
            log "API istegi basarisiz. HTTP kodu: $http_code"
        fi
    else
        log "API baglantisi basarisiz."
    fi
}

# Ana program
main() {
    log "Sensör veri toplama sistemi başlatıldı."

    while true; do

        temperature=$(generate_temperature)
        humidity=$(generate_humidity)

        log "Üretilen veri: Sicaklik=$temperature C, Nem=$humidity %"

        # Sıcaklık doğrulaması
        if (( temperature < -40 || temperature > 85 )); then

            log "VERİ REDDEDİLDİ: Sıcaklık izin verilen aralığın dışında."

        else

            send_reading "$temperature" "$humidity"

        fi

        sleep "$INTERVAL"

    done
}

main "$@"
