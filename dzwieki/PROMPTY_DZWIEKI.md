# Dźwięki i muzyka: lista promptów

> Stan prac: zrealizowane 30 z 34. Brakuje: muzyka_rynek, muzyka_katakumby, muzyka_katedra, muzyka_msza


Pliki wrzucaj do katalogu `dzwieki/` w repozytorium (obok `art/`). Nazwa pliku ma być dokładnie taka jak na liście, rozszerzenie dowolne: `.wav`, `.ogg`, `.mp3` albo `.flac`.
Brakujący plik oznacza, że gra używa mojego zastępczego dźwięku, więc możesz wgrywać po kilka naraz.

## Wymagania techniczne

**Efekty (cz. 1 i 2):**
- format: WAV 16 bit, 44,1 albo 48 kHz (MP3 i OGG też przejdą), mono albo stereo (gra i tak zrobi mono, żeby dźwięk był przestrzenny)
- bez ciszy na początku (prompty są krótkie, bo okno ElevenLabs mieści ok. 450 znaków; każdy zawiera "starts instantly, no silence before it" i orientacyjną długość, a dokładną długość ustaw też w polu Duration): dźwięk ma zaczynać się od razu, bo inaczej strzał będzie opóźniony (ciszę na początku obcinam automatycznie)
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
Single shot of a heavy 1920s revolver: sharp bright crack over a tight low thump, short metallic ring. Close, dry, punchy. Starts instantly at full volume, no silence before it, about 0.7 seconds, fast decay, no echo, no reverb tail, one shot only, no voice, no music.
```
### 2. strzal_obrzyn

**Status: ZREALIZOWANE**


- **Co to jest:** Strzał z obrzyna (shotgun), mocny
- **Długość:** 1-1,5 s
- **Format pliku:** `strzal_obrzyn.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Jeśli brzmi cienko, dopisz deep bass; jeśli ogon jest za długi, skróć go w edytorze. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Single blast of a sawn-off double-barrel shotgun: deep thunderous boom with a crunchy crack and a short rattling tail. Close, dry, powerful. Starts instantly at full volume, no silence before it, about 1.2 seconds, one shot only, no echo, no voice, no music.
```
### 3. strzal_samopal

**Status: ZREALIZOWANE**


- **Co to jest:** Strzał z samopału Pustelnika (prymitywna, głośna broń)
- **Długość:** 0,8-1,2 s
- **Format pliku:** `strzal_samopal.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60-70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Ma brzmieć inaczej niż obrzyn: bardziej dziko i tępo. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Single shot of a crude homemade smoothbore gun: dull wide boom, wooden rattle, hiss of burning powder. Rough, close, dry. Starts instantly at full volume, no silence before it, about 1 second, one shot only, no echo, no voice, no music.
```
### 4. strzal_tommy

**Status: ZREALIZOWANE** (do ponownego wygenerowania: poprzedni był za cichy i bez basu)


- **Co to jest:** Pojedynczy strzał tommy guna (będzie odtwarzany w serii)
- **Długość:** 0,25-0,4 s
- **Format pliku:** `strzal_tommy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 80%; po wygenerowaniu podbij głośność (normalizacja do -1 dB) i dodaj +6 dB basu w equalizerze, jeśli nadal jest cichy (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Sprawdź, czy w pliku jest tylko jeden strzał; jeśli są dwa, utnij po pierwszym. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Single round of a Thompson submachine gun, loud and punchy: deep heavy low-frequency thump with a strong sub-bass body, then a sharp loud crack and a short metallic bolt clack. Big, fat, powerful, close-up, mastered loud and compressed. Dry, short tail, so it can repeat rapidly. Starts instantly at full volume, about 0.3 seconds, one shot only, no voice, no music.
```
### 5. strzal_wrog

**Status: ZREALIZOWANE**


- **Co to jest:** Strzał z broni przeciwników (kultysta, konduktor, zawiadowca)
- **Długość:** 0,5-0,8 s
- **Format pliku:** `strzal_wrog.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,8 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Single rifle or pistol shot from a few metres away: flat, thin sharp crack with a short echo in a stone room. Starts instantly at full volume, no silence before it, about 0.7 seconds, one shot only, no voice, no music.
```
### 6. wybuch_dynamit

**Status: ZREALIZOWANE**


- **Co to jest:** Eksplozja dynamitu
- **Długość:** 2-3 s
- **Format pliku:** `wybuch_dynamit.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60-70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A stick of dynamite exploding: heavy low boom with a sharp crack at the start, falling debris and dirt, short rumbling tail. Close and dramatic. Starts instantly at full volume, no silence before it, about 2.5 seconds, one explosion only, no voice, no music.
```
### 7. cios_biala

**Status: ZREALIZOWANE**


- **Co to jest:** Cios bronią białą (widły, bagnet, sierp, krzyż), także ataki wrogów w zwarciu
- **Długość:** 0,3-0,5 s
- **Format pliku:** `cios_biala.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Heavy melee hit: fast whoosh followed by a wet fleshy impact with a slight metallic scrape. Brutal and short, dry. Starts instantly, no silence before it, about 0.4 seconds, one hit only, no echo, no voice, no music.
```
### 8. magia_czar

**Status: ZREALIZOWANE**


- **Co to jest:** Rzucenie czaru lewą ręką (też dźwięk wyboru ulepszenia)
- **Długość:** 0,5-1 s
- **Format pliku:** `magia_czar.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50-60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Tu możesz dać modelowi więcej swobody, bo to dźwięk magiczny. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Dark magic spell being cast: quick rising whoosh, whispery crackle, low ominous pulse. Occult and eerie, no melody. Starts instantly, no silence before it, about 0.8 seconds, no echo, no voice, no music.
```
### 9. dzwon_kaplicy

**Status: ZREALIZOWANE**


- **Co to jest:** Dzwon w kaplicy na cmentarzu (gracz w niego uderza)
- **Długość:** 4-6 s
- **Format pliku:** `dzwon_kaplicy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 6 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Single strike of a large old church bell: deep and heavy, long ringing decay with a slightly out-of-tune metallic shimmer. Eerie, close. Starts instantly with the strike, no silence before it, about 5 seconds, one strike only, no voice, no music.
```
### 10. wrog_alarm

**Status: ZREALIZOWANE**


- **Co to jest:** Wróg zauważył gracza (kultyści, pasażerowie, topielcy, psy)
- **Długość:** 0,7-1,2 s
- **Format pliku:** `wrog_alarm.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Jeśli model zrobi słowa, zamień w prompcie man na creature. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Short guttural hostile growl and rasp of a zombie-like man noticing someone. Aggressive, dry, no words, horror creature sound. Starts instantly, no silence before it, about 1 second, no echo, no music.
```
### 11. wrog_bol

**Status: ZREALIZOWANE**


- **Co to jest:** Wróg trafiony
- **Długość:** 0,4-0,6 s
- **Format pliku:** `wrog_bol.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 0,6 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Short pained grunt of a zombie-like man being hit: sharp grunt and a wet breath. Dry, no words, horror creature sound. Starts instantly, no silence before it, about 0.5 seconds, no echo, no music.
```
### 12. wrog_smierc

**Status: ZREALIZOWANE**


- **Co to jest:** Śmierć wroga
- **Długość:** 1-1,5 s
- **Format pliku:** `wrog_smierc.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Zombie-like man dying: long rattling groan fading into a last wet gasp and a body slumping. Dry, no words, horror creature sound. Starts instantly, no silence before it, about 1.5 seconds, no echo, no music.
```
### 13. rozczlonkowanie

**Status: ZREALIZOWANE**


- **Co to jest:** Rozerwanie ciała na strzępy
- **Długość:** 0,8-1,2 s
- **Format pliku:** `rozczlonkowanie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1,2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60-70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Gory body bursting apart: heavy wet splat with crunching bone and pieces of flesh landing. Brutal, over-the-top retro shooter gore. Starts instantly, no silence before it, about 1 second, no echo, no voice, no music.
```
### 14. gwizdek_zawiadowcy

**Status: ZREALIZOWANE**


- **Co to jest:** Gwizdek zawiadowcy stacji (przywołuje topielców)
- **Długość:** 1,5-2 s
- **Format pliku:** `gwizdek_zawiadowcy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Loud shrill 1920s railway station master brass whistle: two sharp blasts with slightly sinister reverb. Starts instantly, no silence before it, about 1.2 seconds, no voice, no music.
```

## Część 2: dźwięki tła (odtwarzane losowo co kilka sekund)
### 15. amb_wiatr

**Status: ZREALIZOWANE**


- **Co to jest:** Wiatr (losowo w tle poziomów)
- **Długość:** 5-8 s
- **Format pliku:** `amb_wiatr.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 8 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50-60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Ma nie mieć nagłych szczytów, bo będzie wchodzić w środku akcji. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Cold wind howling through a ruined place at night, slow gusts rising and falling, hollow and lonely, no voice, no music, no sudden loud peak. Technical requirements: starts immediately with no silence at the start, total length about 7 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 16. amb_skrzypienie

**Status: ZREALIZOWANE**


- **Co to jest:** Skrzypiące drewno lub zawias
- **Długość:** 2-3 s
- **Format pliku:** `amb_skrzypienie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A slow creak of an old wooden door or beam under strain, long and drawn out, eerie, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 2.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 17. amb_dzwon

**Status: ZREALIZOWANE**


- **Co to jest:** Odległy dzwon
- **Długość:** 6-8 s
- **Format pliku:** `amb_dzwon.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 8 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single distant church bell tolling slowly, heard from far away across fog, long fade, eerie, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 7 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 18. amb_jek

**Status: ZREALIZOWANE**


- **Co to jest:** Odległy jęk
- **Długość:** 3-4 s
- **Format pliku:** `amb_jek.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 4 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A distant low unsettling groan from somewhere deep underground, inhuman and slow, with a slight echo, no words, horror ambience. Technical requirements: starts immediately with no silence at the start, total length about 3.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 19. amb_pukanie

**Status: ZREALIZOWANE**


- **Co to jest:** Pukanie w drewno od środka
- **Długość:** 1,5-2 s
- **Format pliku:** `amb_pukanie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 2 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70-80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Liczy się rytm: trzy uderzenia. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Three slow muffled knocks on a wooden coffin lid from the inside, hollow, spaced about half a second apart, creepy, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 1.8 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks. Exactly three knocks.
```
### 20. amb_kapanie

**Status: ZREALIZOWANE**


- **Co to jest:** Kapiąca woda
- **Długość:** 0,7-1 s
- **Format pliku:** `amb_kapanie.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 1 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 80% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
A single water drop falling into a puddle in a stone cellar, clear with a short echo, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 0.8 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks. Exactly one drop.
```
### 21. amb_szepty

**Status: ZREALIZOWANE**


- **Co to jest:** Szepty
- **Długość:** 3-5 s
- **Format pliku:** `amb_szepty.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 5 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 50% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Ma nie zawierać zrozumiałych słów. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Several indistinct whispering voices overlapping, breathy and sinister, no clear words, a dark room with slight reverb, horror ambience. Technical requirements: starts immediately with no silence at the start, total length about 4 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 22. amb_lancuchy

**Status: ZREALIZOWANE**


- **Co to jest:** Poruszane łańcuchy
- **Długość:** 2-3 s
- **Format pliku:** `amb_lancuchy.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 60% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Heavy rusty chains dragging and clinking on a stone floor, slow, metallic, no voice, no music. Technical requirements: starts immediately with no silence at the start, total length about 2.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks.
```
### 23. amb_wrona

**Status: ZREALIZOWANE**


- **Co to jest:** Krakanie wrony
- **Długość:** 2-3 s
- **Format pliku:** `amb_wrona.wav` (lub .ogg / .mp3)
- **Narzędzie i ustawienia:** **ElevenLabs, zakładka Sound Effects.** Duration: 3 s (ustaw ręcznie, nie zostawiaj Auto). Prompt influence: 70% (wysoko, bo to ma być dokładnie ten dźwięk). Loop: wyłączony. Wygeneruj 3-4 warianty, wybierz najlepszy. Zapis: WAV, jeśli plan na to pozwala, inaczej MP3.

```text
Two harsh caws of a crow on a quiet night, slightly distant, with some echo, no music. Technical requirements: starts immediately with no silence at the start, total length about 2.5 seconds, fades out naturally to silence at the end, one continuous sound, no music, no sudden loud peaks. Exactly two caws.
```

## Część 3: muzyka
### 24. muzyka_pociag

**Status: ZREALIZOWANE**


- **Poziom:** Poziom 1: nocny pociąg
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_pociag.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 40-50%, Style Influence: 70-80%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Rytm kół ma być cichy i równy, bez perkusji. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient, slow and tense. Deep drone, steady rhythmic clatter of train wheels on rails as a soft pulse, distant church bell now and then, low strings. 1920s horror atmosphere, no vocals, no drums, no melody that stands out, seamless loop. Technical requirements: instrumental only, no vocals, steady intensity throughout, no big finale, final 3 seconds fade out, about 2 minutes.
```
### 25. muzyka_stacja

**Status: ZREALIZOWANE**


- **Poziom:** Poziom 2: stacja bez nazwy
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_stacja.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50%, Style Influence: 70%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Pozytywka ma grać rzadko i wolno. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient, empty railway station at night. Howling wind, a lonely out-of-tune music box melody played slowly, low drone, sparse metallic noises. Creepy, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 26. muzyka_cmentarz

**Status: ZREALIZOWANE**


- **Poziom:** Poziom 3: cmentarz przy torach
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_cmentarz.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 40%, Style Influence: 75%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Organy mają być głównym instrumentem. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark gothic ambient. Slow church organ chords, distant tolling bells, cold wind, low choir pad without words. Mournful and menacing, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 27. muzyka_dom

**Status: ZREALIZOWANE**


- **Poziom:** Poziom 4: zakład pogrzebowy
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_dom.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50%, Style Influence: 70%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Ma być cicho i niepokojąco, nie głośno. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient with a funeral parlour feel. Slow detuned piano notes, low cello drone, quiet clock ticking, distant whispers. Unsettling and quiet, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 28. muzyka_mokradla

**Status: ZREALIZOWANE**


- **Poziom:** Poziom 5: mokradła
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_mokradla.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50-60%, Style Influence: 65-70%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Szukaj brzmienia podwodnego, wolnego i mglistego. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark ambient swamp at night. Deep underwater drone, slow dripping water, distant foghorn-like brass, croaking and bubbling sounds, a lonely bowed saw melody. Damp and hopeless, no vocals, no drums, seamless loop. Technical requirements: instrumental only, no vocals, starts immediately with no silent intro, steady intensity throughout, no big finale, final 3 seconds fade out so it can loop, about 2 minutes.
```
### 29. muzyka_boss

**Status: ZREALIZOWANE**


- **Poziom:** Walka z bossem (wszystkie poziomy)
- **Długość:** 60-120 s, w pętli
- **Format pliku:** `muzyka_boss.mp3` (lub .wav / .ogg), stereo
- **Narzędzie i ustawienia:** **Suno** (najnowszy model), tryb Custom. Włącz **Instrumental**, tekst piosenki zostaw pusty, prompt wklej do pola Style of Music. Weirdness: 50%, Style Influence: 80%. Wygeneruj dwa warianty i wybierz spokojniejszy, bez wyraźnej melodii. Ten utwór ma być głośniejszy i wolno miażdżący, ale nadal bez wokalu. Tempo ok. 90 BPM. Długość: poproś o około 2 minuty (jeśli utwór jest krótszy, użyj Extend). Zapis: WAV, jeśli plan na to pozwala, inaczej MP3. Zamiennik: **Udio**, tryb instrumental, długość maksymalna.

```text
Instrumental dark industrial horror combat music. Heavy slow pounding drums like a steam hammer, distorted low brass and strings, tense ostinato, metallic hits, a menacing church organ underneath. Aggressive and relentless, 90 bpm, no vocals, seamless loop. Technical requirements: instrumental only, no vocals, steady intensity throughout, no big finale, final 3 seconds fade out, about 2 minutes.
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

**Status: ZREALIZOWANE**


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
