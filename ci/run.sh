#!/bin/bash
# Uruchamia gre pod wirtualnym ekranem i zbiera zrzuty + logi do shots/
set -x
ROOT="$PWD"; mkdir -p shots work && cd work
gh release view -R UZDoom/UZDoom --json tagName,assets --jq '.tagName, .assets[].name' > "$ROOT/shots/uzdoom_assets.txt"
gh release download -R UZDoom/UZDoom --pattern '*.AppImage' --dir uz
gh release download -R freedoom/freedoom --pattern 'freedoom-[0-9]*.zip' --dir fd
unzip -q fd/*.zip -d fd
APP="$(ls uz/*.AppImage | grep -viE 'arm|aarch' | head -1)"; chmod +x "$APP"; export APPIMAGE_EXTRACT_AND_RUN=1; APP="$PWD/$APP"
WAD="$(find "$PWD/fd" -name freedoom2.wad | head -1)"
for s in "$ROOT"/ci/scen/*.cfg; do
    n="$(basename "$s" .cfg)"; mkdir -p "$ROOT/shots/$n" "home_$n"
    EXTRA=()
    case "$n" in
        gra_Wiedzma) EXTRA=(+set playerclass Wiedźma +map MAP01) ;;
        gra_Ksiadz) EXTRA=(+set playerclass Ksiądz +map MAP01) ;;
        gra_*) EXTRA=(+set playerclass "${n#gra_}" +map MAP01) ;;
        stacja) EXTRA=(+set playerclass Pustelnik +map MAP02) ;;
    esac
    HOME="$PWD/home_$n" timeout 150 xvfb-run -a -s "-screen 0 1280x720x24" "$APP" \
        -iwad "$WAD" -file "$ROOT/out/popielna_msza.pk3" -nosound -nomusic \
        +set vid_preferbackend 0 +set vid_fullscreen 0 +set win_w 1280 +set win_h 720 \
        +set screenshot_dir "$ROOT/shots/$n" +set queryiwad 0 +set wipetype 0 +set i_pauseinbackground 0 \
        "${EXTRA[@]}" +exec "$s" > "$ROOT/shots/$n/log.txt" 2>&1
    echo "exit $?" >> "$ROOT/shots/$n/log.txt"
done
