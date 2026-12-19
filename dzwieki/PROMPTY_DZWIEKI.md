# Dźwięki i muzyka: lista promptów

> Stan prac: zrealizowane 1 z 34. Brakuje: strzal_obrzyn, strzal_samopal, strzal_tommy, strzal_wrog, wybuch_dynamit, cios_biala, magia_czar, dzwon_kaplicy, wrog_alarm, wrog_bol, wrog_smierc, rozczlonkowanie, gwizdek_zawiadowcy, amb_wiatr, amb_skrzypienie, amb_dzwon, amb_jek, amb_pukanie, amb_kapanie, amb_szepty, amb_lancuchy, amb_wrona, muzyka_pociag, muzyka_stacja, muzyka_cmentarz, muzyka_dom, muzyka_mokradla, muzyka_boss, muzyka_rynek, muzyka_szpital, muzyka_katakumby, muzyka_katedra, muzyka_msza


Pliki wrzucaj do katalogu `dzwieki/` w repozytorium (obok `art/`). Nazwa pliku ma być dokładnie taka jak na liście, rozszerzenie dowolne: `.wav`, `.ogg`, `.mp3` albo `.flac`.
Brakujący plik oznacza, że gra używa mojego zastępczego dźwięku, więc możesz wgrywać po kilka naraz.

## Wymagania techniczne

**Efekty (cz. 1 i 2):**
- format: WAV 16 bit, 44,1 albo 48 kHz (MP3 i OGG też przejdą), mono albo stereo (gra i tak zrobi mono, żeby dźwięk był przestrzenny)
- bez ciszy na początku (każdy prompt ma teraz dopisek Technical requirements: dźwięk zaczyna się natychmiast, ma dokładną długość i nie ma echa ani powtórzeń): dźwięk ma zaczynać się od razu, bo inaczej strzał będzie opóźniony (ciszę na początku obcinam automatycznie)
- jedno zdarzenie w jednym pliku (jeden strzał, jedno uderzenie), bez muzyki i bez słów
- głośność: nie przejmuj się, normalizuję do tej samej wartości szczytowej
- długość: podana przy każdym pliku (to maksimum, dłuższe mnie nie interesuje)
- generuj po 3-4 warianty i wybierz najlepszy, ElevenLabs dobrze reaguje na dopisek „short" i podanie czasu

**Muzyka (cz. 3):**
- format: MP3, WAV albo OGG, stereo, 44,1 albo 48 kHz
- długość: 60-120 s, muzyka gra w pętli. Najlepiej, żeby początek i koniec były podobne: poproś o „seamless loop" albo „fade in and fade out" i wytnij końcowy ogon. Jeśli nie wyjdzie idealnie, nie szkodzi.
- bez wokalu i bez wyraźnej melodii, bo będzie grać przez 30 minut (poziom ma trwać dłużej)
- głośność wyrównuję automatycznie

## Gdzie czego użyć

- **ElevenLabs Sound Effects**, Stable Audio albo Envato SoundGen: efekty (część 1 i 2)
- **Suno** albo **Udio**: muzyka (część 3). Wklej prompt jako styl, tryb „Instrumental"; tytuł dowolny.
- Ustawienia i nazwy przycisków w tych narzędziach się zmieniają. Jeśli którejś opcji nie ma, zostaw domyślną. Najważniejsze są: ręcznie ustawiona długość (efekty) i tryb instrumentalny (muzyka).
- Zawsze sprawdź licencję planu, którego używasz, zanim rozdasz grę więcej osobom niż do prywatnych testów.

Format poniżej to `nazwa pliku - pełny prompt`, zgodnie z Twoją prośbą: kopiujesz prompt, generujesz, zapisujesz pod tą nazwą.

## Część 1: efekty bojowe i wrogowie
### 1. strzal_rewolwer

**Status: ZREALIZOWANE**


- **Co to jest:** Pojedynczy strzał z rewolweru gracza
- **Długość:** 0,6-1 s
- **Format pliku:** `strzal_rewolwer.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single shot from a heavy 1920s six-shot revolver, sharp crack with a short metallic ring and a very short room tail, close and punchy, dry, no echo, no voice, no music, one shot only. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 0.7 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. The loudest point must be within the first 10 milliseconds, bright sharp crack on top of a tight low thump.
```
### 2. strzal_obrzyn

**Status: BRAK**


- **Co to jest:** Strzał z obrzyna (shotgun), mocny
- **Długość:** 1-1,5 s
- **Format pliku:** `strzal_obrzyn.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Jeśli brzmi cienko, dopisz deep bass; jeśli ogon jest za długi, skróć go w edytorze. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single blast from a sawn-off double-barrel shotgun, deep thunderous boom with a crunchy mid-range crack and a short rattling tail, close, dry, powerful, no voice, no music, one shot only. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 1.2 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. Very loud deep boom with a sharp crack at the very start.
```
### 3. strzal_samopal

**Status: BRAK**


- **Co to jest:** Strzał z samopału Pustelnika (prymitywna, głośna broń)
- **Długość:** 0,8-1,2 s
- **Format pliku:** `strzal_samopal.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60-70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Ma brzmieć inaczej niż obrzyn: bardziej dziko i tępo. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single shot from a crude homemade smoothbore gun, a dull wide boom with a wooden rattle and a puff of burning powder hiss, rough and unpolished, close, dry, no voice, no music, one shot only. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 1.0 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. Dull wide boom, slightly slower attack than a modern gun.
```
### 4. strzal_tommy

**Status: BRAK**


- **Co to jest:** Pojedynczy strzał tommy guna (będzie odtwarzany w serii)
- **Długość:** 0,25-0,4 s
- **Format pliku:** `strzal_tommy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Sprawdź, czy w pliku jest tylko jeden strzał; jeśli są dwa, utnij po pierwszym. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single round from a Thompson submachine gun, a tight sharp crack with a short metallic clack of the bolt, very short decay with no tail, dry, one shot only, so it can be repeated rapidly without muddying. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 0.3 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. Extremely short, so it can be fired repeatedly 10 times per second.
```
### 5. strzal_wrog

**Status: BRAK**


- **Co to jest:** Strzał z broni przeciwników (kultysta, konduktor, zawiadowca)
- **Długość:** 0,5-0,8 s
- **Format pliku:** `strzal_wrog.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,8 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single rifle or pistol shot from a distance of a few metres, flatter and thinner than a player weapon, a sharp crack and a short echo in a stone room, one shot only, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 0.6 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```
### 6. wybuch_dynamit

**Status: BRAK**


- **Co to jest:** Eksplozja dynamitu
- **Długość:** 2-3 s
- **Format pliku:** `wybuch_dynamit.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60-70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A stick of dynamite exploding, a heavy low boom with a crack at the start, falling debris and dirt, a short rumbling tail, close and dramatic, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 2.5 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. The blast hits at the very first millisecond, followed by rumbling debris.
```
### 7. cios_biala

**Status: BRAK**


- **Co to jest:** Cios bronią białą (widły, bagnet, sierp, krzyż), także ataki wrogów w zwarciu
- **Długość:** 0,3-0,5 s
- **Format pliku:** `cios_biala.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A heavy melee hit, a fast whoosh followed by a wet fleshy impact with a slight metallic scrape, brutal and short, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 0.4 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. The impact happens within the first 150 milliseconds.
```
### 8. magia_czar

**Status: BRAK**


- **Co to jest:** Rzucenie czaru lewą ręką (też dźwięk wyboru ulepszenia)
- **Długość:** 0,5-1 s
- **Format pliku:** `magia_czar.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50-60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Tu możesz dać modelowi więcej swobody, bo to dźwięk magiczny. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A dark magic spell being cast, a quick rising whoosh with a whispery crackle and a low ominous pulse, occult and eerie, short, no melody, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 0.8 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```
### 9. dzwon_kaplicy

**Status: BRAK**


- **Co to jest:** Dzwon w kaplicy na cmentarzu (gracz w niego uderza)
- **Długość:** 4-6 s
- **Format pliku:** `dzwon_kaplicy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 6 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single strike of a large old church bell, deep and heavy, a long ringing decay with a slightly out-of-tune metallic shimmer, eerie, close, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 5 seconds, long natural ringing decay, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording. The strike is at the very start, then a long ringing decay.
```
### 10. wrog_alarm

**Status: BRAK**


- **Co to jest:** Wróg zauważył gracza (kultyści, pasażerowie, topielcy, psy)
- **Długość:** 0,7-1,2 s
- **Format pliku:** `wrog_alarm.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Jeśli model zrobi słowa, zamień w prompcie man na creature. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A short guttural hostile growl and rasp of a zombie-like man noticing someone, aggressive, dry, no words, horror game creature sound. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 1.0 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```
### 11. wrog_bol

**Status: BRAK**


- **Co to jest:** Wróg trafiony
- **Długość:** 0,4-0,6 s
- **Format pliku:** `wrog_bol.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,6 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A short pained grunt of a zombie-like man being hit, a sharp grunt and a wet breath, dry, no words, horror game creature sound. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 0.5 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```
### 12. wrog_smierc

**Status: BRAK**


- **Co to jest:** Śmierć wroga
- **Długość:** 1-1,5 s
- **Format pliku:** `wrog_smierc.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A zombie-like man dying, a long rattling groan fading into a last wet gasp and a body slumping, dry, no words, horror game creature sound. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 1.3 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```
### 13. rozczlonkowanie

**Status: BRAK**


- **Co to jest:** Rozerwanie ciała na strzępy
- **Długość:** 0,8-1,2 s
- **Format pliku:** `rozczlonkowanie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60-70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A gory body bursting apart, a heavy wet splat with crunching bone and flesh pieces landing, brutal, over-the-top retro shooter gore, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 1.0 seconds, fast natural decay, no echo, no reverb tail, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```
### 14. gwizdek_zawiadowcy

**Status: BRAK**


- **Co to jest:** Gwizdek zawiadowcy stacji (przywołuje topielców)
- **Długość:** 1,5-2 s
- **Format pliku:** `gwizdek_zawiadowcy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A loud shrill railway station master whistle, two sharp blasts with a slightly sinister reverb, 1920s brass whistle, no voice, no music. Technical requirements: exactly one single event, the sound starts at the very first millisecond with an instant sharp attack, no silence and no fade-in at the start, total length about 1.8 seconds, natural decay, no rattling, no repeated hits, no background noise, no music, no voice, dry close-mic recording.
```

## Część 2: dźwięki tła (odtwarzane losowo co kilka sekund)
### 15. amb_wiatr

**Status: BRAK**


- **Co to jest:** Wiatr (losowo w tle poziomów)
- **Długość:** 5-8 s
- **Format pliku:** `amb_wiatr.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 8 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50-60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Ma nie mieć nagłych szczytów, bo będzie wchodzić w środku akcji. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Cold wind howling through a ruined place at night, slow gusts rising and falling, hollow and lonely, no voice, no music, no sudden loud peak. Technical requirements: starts immediately with no silence at the start, total length about 7 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 16. amb_skrzypienie

**Status: BRAK**


- **Co to jest:** Skrzypiące drewno lub zawias
- **Długość:** 2-3 s
- **Format pliku:** `amb_skrzypienie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A slow creak of an old wooden door or beam under strain, long and drawn out, eerie, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 2.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 17. amb_dzwon

**Status: BRAK**


- **Co to jest:** Odległy dzwon
- **Długość:** 6-8 s
- **Format pliku:** `amb_dzwon.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 8 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single distant church bell tolling slowly, heard from far away across fog, long fade, eerie, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 7 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 18. amb_jek

**Status: BRAK**


- **Co to jest:** Odległy jęk
- **Długość:** 3-4 s
- **Format pliku:** `amb_jek.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 4 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A distant low unsettling groan from somewhere deep underground, inhuman and slow, with a slight echo, no words, horror ambience. Technical requirements: starts immediately with no silence at the start, total length about 3.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 19. amb_pukanie

**Status: BRAK**


- **Co to jest:** Pukanie w drewno od środka
- **Długość:** 1,5-2 s
- **Format pliku:** `amb_pukanie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Liczy się rytm: trzy uderzenia. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Three slow muffled knocks on a wooden coffin lid from the inside, hollow, spaced about half a second apart, creepy, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 1.8 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks. Exactly three knocks.
```
### 20. amb_kapanie

**Status: BRAK**


- **Co to jest:** Kapiąca woda
- **Długość:** 0,7-1 s
- **Format pliku:** `amb_kapanie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single water drop falling into a puddle in a stone cellar, clear with a short echo, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 0.8 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks. Exactly one drop.
```
### 21. amb_szepty

**Status: BRAK**


- **Co to jest:** Szepty
- **Długość:** 3-5 s
- **Format pliku:** `amb_szepty.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Ma nie zawierać zrozumiałych słów. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Several indistinct whispering voices overlapping, breathy and sinister, no clear words, a dark room with slight reverb, horror ambience. Technical requirements: starts immediately with no silence at the start, total length about 4 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 22. amb_lancuchy

**Status: BRAK**


- **Co to jest:** Poruszane łańcuchy
- **Długość:** 2-3 s
- **Format pliku:** `amb_lancuchy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Heavy rusty chains dragging and clinking on a stone floor, slow, metallic, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 2.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 23. amb_wrona

**Status: BRAK**


- **Co to jest:** Krakanie wrony
- **Długość:** 2-3 s
- **Format pliku:** `amb_wrona.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Two harsh caws of a crow on a quiet night, slightly distant, with some echo, no music. Technical requirements: starts immediately with no silence at the start, total length about 2.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks. Exactly two caws.
```

## Część 3: muzyka
### 24. muzyka_pociag

**Status: BRAK**


- **Poziom:** Poziom 1: nocny pociąg
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_pociag.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 40-50%, Style Influence: 70-80%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Rytm kół ma być cichy i równy, bez perkusji. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient, slow and tense. Deep drone, steady rhythmic clatter of train wheels on rails as a soft pulse, distant church bell now and then, low strings. 1920s horror atmosphere, no vocals, no drums, no melody that stands out, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 25. muzyka_stacja

**Status: BRAK**


- **Poziom:** Poziom 2: stacja bez nazwy
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_stacja.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50%, Style Influence: 70%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Pozytywka ma grać rzadko i wolno. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient, empty railway station at night. Howling wind, a lonely out-of-tune music box melody played slowly, low drone, sparse metallic noises. Creepy, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 26. muzyka_cmentarz

**Status: BRAK**


- **Poziom:** Poziom 3: cmentarz przy torach
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_cmentarz.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 40%, Style Influence: 75%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Organy mają być głównym instrumentem. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark gothic ambient. Slow church organ chords, distant tolling bells, cold wind, low choir pad without words. Mournful and menacing, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 27. muzyka_dom

**Status: BRAK**


- **Poziom:** Poziom 4: zakład pogrzebowy
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_dom.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50%, Style Influence: 70%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Ma być cicho i niepokojąco, nie głośno. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient with a funeral parlour feel. Slow detuned piano notes, low cello drone, quiet clock ticking, distant whispers. Unsettling and quiet, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 28. muzyka_mokradla

**Status: BRAK**


- **Poziom:** Poziom 5: mokradła
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_mokradla.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Szukaj brzmienia podwodnego, wolnego i mglistego. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient swamp at night. Deep underwater drone, slow dripping water, distant foghorn-like brass, croaking and bubbling sounds, a lonely bowed saw melody. Damp and hopeless, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 29. muzyka_boss

**Status: BRAK**


- **Poziom:** Walka z bossem (wszystkie poziomy)
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_boss.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50%, Style Influence: 80%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Ten utwór ma być głośniejszy i wolno miażdżący, ale nadal bez wokalu. Tempo ok. 90 BPM. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark industrial horror combat music. Heavy slow pounding drums like a steam hammer, distorted low brass and strings, tense ostinato, metallic hits, a menacing church organ underneath. Aggressive and relentless, 90 bpm, no vocals, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```

## Co dalej

Po wgraniu plików uruchamia się nowa wersja (zrobię ją automatycznie). Napisz, które dźwięki Ci nie pasują, to zmienię prompt.
### 30. muzyka_rynek

**Status: BRAK**


- **Poziom:** Poziom 7: Rynek Popiołów
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_rynek.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy. Długość: około 2 minuty (jeśli krócej, użyj Extend). Zapis: WAV lub MP3. Zamiennik: **Udio**, tryb instrumental.

```text
Instrumental dark ambient abandoned town square at night. Slow detuned music box, distant clock ticking, soft wind, low cello drone, hollow footsteps echo. Eerie and empty, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 31. muzyka_szpital

**Status: BRAK**


- **Poziom:** Poziom 8: Szpital Świętego Łazarza
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_szpital.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy. Długość: około 2 minuty (jeśli krócej, użyj Extend). Zapis: WAV lub MP3. Zamiennik: **Udio**, tryb instrumental.

```text
Instrumental dark ambient abandoned hospital. Flickering electrical hum, slow heartbeat-like pulse, thin high strings, metallic scrapes, muffled distant moaning pads. Clinical and sickening, no vocals, no melody, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 32. muzyka_katakumby

**Status: BRAK**


- **Poziom:** Poziom 9: Katakumby
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_katakumby.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy. Długość: około 2 minuty (jeśli krócej, użyj Extend). Zapis: WAV lub MP3. Zamiennik: **Udio**, tryb instrumental.

```text
Instrumental dark ambient catacombs. Deep cavernous drone, dripping water with long reverb, low bowed bass, faint whispering choir pads, rattling of bones. Claustrophobic, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 33. muzyka_katedra

**Status: BRAK**


- **Poziom:** Poziom 10: Katedra
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_katedra.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy. Długość: około 2 minuty (jeśli krócej, użyj Extend). Zapis: WAV lub MP3. Zamiennik: **Udio**, tryb instrumental.

```text
Instrumental dark gothic ambient in an empty cathedral. Slow pipe organ chords, huge reverb, distant tolling bell, low choir drone, cold and solemn. Sacred but wrong, no vocals words, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 34. muzyka_msza

**Status: BRAK**


- **Poziom:** Poziom 11: Popielna Msza (finał)
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_msza.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy. Długość: około 2 minuty (jeśli krócej, użyj Extend). Zapis: WAV lub MP3. Zamiennik: **Udio**, tryb instrumental.

```text
Instrumental epic dark gothic finale. Heavy slow pipe organ, tolling bell, low war drums building, dissonant choir swells, grinding strings. Apocalyptic ritual, no vocal words, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
