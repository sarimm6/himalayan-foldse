#!/usr/bin/env bash
# Download the official Himalayan Database (v2.75, Autumn-Winter 2025 update) and
# extract the exped/peaks DBF tables into data/raw/HIMDATA.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data/raw
curl -fL --retry 3 -o data/raw/himalayan_database_v2.75.zip \
  "https://www.himalayandatabase.com/downloads/Himalayan%20Database.zip"
cd data/raw
unzip -q -o himalayan_database_v2.75.zip 'Himalayan Database/HIMDATA/exped.*' 'Himalayan Database/HIMDATA/peaks.*'
rm -rf HIMDATA && mv "Himalayan Database/HIMDATA" HIMDATA && rmdir "Himalayan Database"
ls -la HIMDATA
