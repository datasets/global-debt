#!/bin/sh
# Download the IMF Global Debt Database series from the IMF DataMapper API into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
api=https://www.imf.org/external/datamapper/api/v1
for s in HH_ALL NFC_ALL HH_LS NFC_LS PVD_LS GG_DEBT_GDP CG_DEBT_GDP; do
  curl -fsSL -A "$ua" "$api/$s" -o "archive/$s.json"
done
curl -fsSL -A "$ua" "$api/indicators" -o archive/indicators.json
curl -fsSL -A "$ua" "$api/countries" -o archive/countries.json
curl -fsSL -A "$ua" "$api/groups" -o archive/groups.json
curl -fsSL -A "$ua" "$api/regions" -o archive/regions.json
