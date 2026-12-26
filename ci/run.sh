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
    n="$(basename "$s" .cfg)"
    if [ -f "$ROOT/ci/only.txt" ] && ! grep -qx "$n" "$ROOT/ci/only.txt"; then continue; fi
    T=300; case "$n" in kampania_*) T=480 ;; sekrety_[A-Z]*_MAP*) T=200 ;; esac
    mkdir -p "$ROOT/shots/$n" "home_$n"
    EXTRA=()
    case "$n" in
        sekrety_[A-Z]*_MAP*) c_="${n#sekrety_}"; EXTRA=(+set playerclass "${c_%_MAP*}" +map "${n##*_}") ;;
        kampania_*) EXTRA=(+set playerclass "${n#kampania_}" +map MAP01) ;;
        gra_*) EXTRA=(+set playerclass "${n#gra_}" +map MAP01) ;;
        nowe_ik) EXTRA=(+set playerclass Pustelnik +map MAP01) ;;
        katedra_drzwi) EXTRA=(+set playerclass Weteran +map MAP10) ;;
        qsave) EXTRA=(+set playerclass Weteran +map MAP02) ;;
        dyn2) EXTRA=(+set playerclass Weteran +map MAP02) ;;
        dev) EXTRA=(+set playerclass Pustelnik +map MAP02) ;;
        gate) EXTRA=(+set playerclass Weteran +map MAP04) ;;
        dyn) EXTRA=(+set playerclass Weteran +map MAP01) ;;
        drzwi2) EXTRA=(+set playerclass Weteran +map MAP02) ;;
        menu) EXTRA=(+set playerclass Weteran +map MAP02) ;;
        smierc) EXTRA=(+set playerclass Weteran +map MAP02) ;;
        drzwi) EXTRA=(+set playerclass Pustelnik +map MAP01) ;;
        sekrety_wagony) EXTRA=(+set playerclass Pustelnik +map MAP01) ;;
        sekrety_rynek) EXTRA=(+set playerclass Weteran +map MAP07) ;;
        sekrety_dom) EXTRA=(+set playerclass Pustelnik +map MAP05) ;;
        wagony) EXTRA=(+set playerclass Pustelnik +map MAP01) ;;
        mokradla) EXTRA=(+set playerclass Pustelnik +map MAP06) ;;
        ulepszenia) EXTRA=(+set playerclass Pustelnik +map MAP05) ;;
        tommy) EXTRA=(+set playerclass Weteran +map MAP05) ;;
        bronie2) EXTRA=(+set playerclass Weteran +map MAP05) ;;
        padkeys) EXTRA=(+map MAP01) ;;
        rynek) EXTRA=(+set playerclass Weteran +map MAP07) ;;
        wrogowie2) EXTRA=(+set playerclass Weteran +map MAP07) ;;
        szpital) EXTRA=(+set playerclass Weteran +map MAP08) ;;
        katakumby) EXTRA=(+set playerclass Weteran +map MAP09) ;;
        katedra) EXTRA=(+set playerclass Weteran +map MAP10) ;;
        msza) EXTRA=(+set playerclass Weteran +map MAP11) ;;
        dom) EXTRA=(+set playerclass Pustelnik +map MAP05) ;;
        stacja_w) EXTRA=(+set playerclass Pustelnik +map MAP02) ;;
        cm_exit) EXTRA=(+set playerclass Pustelnik +map MAP04) ;;
        stacja) EXTRA=(+set playerclass Pustelnik +map MAP02) ;;
        cmentarz) EXTRA=(+set playerclass Pustelnik +map MAP04) ;;
        grabarz) EXTRA=(+set playerclass Pustelnik +map MAP04) ;;
    esac
    HOME="$PWD/home_$n" timeout $T xvfb-run -a -s "-screen 0 1280x720x24" "$APP" \
        -iwad "$WAD" -file "$ROOT/out/popielna_msza.pk3" -nosound -nomusic \
        +set vid_preferbackend 0 +set vid_fullscreen 0 +set win_w 1280 +set win_h 720 \
        +set screenshot_dir "$ROOT/shots/$n" +set queryiwad 0 +set wipetype 0 +set i_pauseinbackground 0 \
        "${EXTRA[@]}" +exec "$s" > "$ROOT/shots/$n/log.txt" 2>&1
    echo "exit $?" >> "$ROOT/shots/$n/log.txt"
done

# przejście całą drogą gracza: tytuł -> menu -> wybór postaci -> poziom trudności -> wstęp
i=0
for cls in Weteran; do
    out="$ROOT/shots/menu_$cls"; mkdir -p "$out" "home_menu_$cls"
    Xvfb :9 -screen 0 1280x720x24 >/dev/null 2>&1 & X=$!; sleep 1
    DISPLAY=:9 HOME="$PWD/home_menu_$cls" timeout 120 "$APP" -iwad "$WAD" -file "$ROOT/out/popielna_msza.pk3" -nosound -nomusic \
        +set vid_preferbackend 0 +set vid_fullscreen 0 +set win_w 1280 +set win_h 720 +set queryiwad 0 +set wipetype 0 \
        +set i_pauseinbackground 0 > "$out/log.txt" 2>&1 & G=$!
    sleep 25
    W="$(DISPLAY=:9 xdotool search --onlyvisible --name . | tail -1)"; DISPLAY=:9 xdotool windowfocus "$W"
    key(){ DISPLAY=:9 xdotool keydown "$1"; sleep .2; DISPLAY=:9 xdotool keyup "$1"; sleep "${2:-1.5}"; }
    shot(){ DISPLAY=:9 import -window root -resize 640x360 "$out/$1.png"; }
    key Escape; key Return 2
    for ((k=0; k<i; k++)); do key Down; done
    shot a_klasa; key Return 2; shot b_trudnosc; key Return 5
    shot c_wstep; key space; key space; key space; shot d_karta; key space 3; shot e_gra
    key f .3; shot f_magia; sleep 2; key g 1; shot g_zdolnosc
    kill $G 2>/dev/null; wait $G; kill $X; wait $X 2>/dev/null
    i=$((i+1))
done
