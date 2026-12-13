#!/bin/sh
# Buduje pliki wydania: ./release.sh 0.2  ->  wrzuc popielna_msza.pk3 i version.txt z out/ do GitHub Release
[ -n "$1" ] || { echo "Podaj numer wersji"; exit 1; }
python3 build.py && echo "$1 $(sha256sum out/popielna_msza.pk3 | cut -d' ' -f1)" > out/version.txt
