#!/bin/sh
# Popielna Msza - aktualizacja i start (Bazzite / Linux)
SRC="$(cd "$(dirname "$0")" && pwd)"
DST="$HOME/.var/app/org.zdoom.UZDoom"
mkdir -p "$DST"
BASE="$(tr -d '\r\n' < "$SRC/serwer.txt")"
PK3="$DST/popielna_msza.pk3"

# pierwsze uruchomienie: UZDoom i Freedoom
if ! flatpak info org.zdoom.UZDoom >/dev/null 2>&1; then
    echo "Instaluje UZDoom..."
    flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo &&
    flatpak install --user -y flathub org.zdoom.UZDoom || { echo "Nie udalo sie zainstalowac UZDoom"; exit 1; }
fi
if [ ! -f "$DST/freedoom2.wad" ]; then
    echo "Pobieram Freedoom..."
    API="${FREEDOOM_API:-https://api.github.com/repos/freedoom/freedoom/releases/latest}"
    url="$(curl -fsSL "$API" | python3 -c 'import sys,json,re
print(next(a["browser_download_url"] for a in json.load(sys.stdin)["assets"] if re.fullmatch(r"freedoom-[0-9.]+\.zip",a["name"])))')" &&
    curl -fsSL -o "$DST/freedoom.zip" "$url" &&
    python3 -c 'import sys,zipfile
z=zipfile.ZipFile(sys.argv[1]); n=next(n for n in z.namelist() if n.endswith("freedoom2.wad"))
open(sys.argv[2],"wb").write(z.read(n))' "$DST/freedoom.zip" "$DST/freedoom2.wad"
    rm -f "$DST/freedoom.zip"
    [ -f "$DST/freedoom2.wad" ] || { echo "Nie udalo sie pobrac Freedoom"; exit 1; }
fi

update() {
    info="$(curl -fsSL --connect-timeout 5 --max-time 20 "$BASE/version.txt")" || return 0
    set -- $(printf '%s' "$info" | tr -d '\r')
    ver="$1"; sum="$2"
    [ -n "$sum" ] || return 0
    [ -f "$PK3" ] && [ "$(sha256sum "$PK3" | cut -d' ' -f1)" = "$sum" ] && return 0
    echo "Pobieram wersje $ver..."
    curl -fsSL --connect-timeout 5 --max-time 600 -o "$PK3.new" "$BASE/popielna_msza.pk3" &&
    [ "$(sha256sum "$PK3.new" | cut -d' ' -f1)" = "$sum" ] &&
    mv "$PK3.new" "$PK3" &&
    echo "$ver" > "$DST/.wersja"
    rm -f "$PK3.new"
}
update
# instrukcja PDF obok skryptu (best-effort, odswiezana przy nowej wersji)
if [ ! -f "$SRC/Popielna_Msza_instrukcja.pdf" ] || [ "$(cat "$SRC/wersja_pdf.txt" 2>/dev/null)" != "$(tr -d '\r' < "$DST/.wersja" 2>/dev/null)" ]; then
    curl -fsSL --connect-timeout 5 --max-time 120 -o "$SRC/instrukcja.tmp" "$BASE/Popielna_Msza_instrukcja.pdf" &&
    mv "$SRC/instrukcja.tmp" "$SRC/Popielna_Msza_instrukcja.pdf" && cp "$DST/.wersja" "$SRC/wersja_pdf.txt" 2>/dev/null
    rm -f "$SRC/instrukcja.tmp"
fi

[ -f "$PK3" ] || { echo "Brak gry: sprawdz internet i adres w serwer.txt"; exit 1; }
exec flatpak run org.zdoom.UZDoom -iwad "$DST/freedoom2.wad" -file "$PK3" "$@"
