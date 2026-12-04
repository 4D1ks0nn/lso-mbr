# LSO MBR Gdynia – aplikacja dla liturgicznej służby ołtarza

Strona statyczna (GitHub Pages) z nauką dla aspirantów i ministrantów, zakładką „Dziś" (kolor, okres, wspomnienia
wg kalendarza Archidiecezji Gdańskiej) i zakładką „Info" z ogłoszeniami parafialnymi.

## Uruchomienie (jednorazowo)
1. Załóż repozytorium publiczne (GitHub → New repository), np. `lso-mbr`.
2. Wgraj całą zawartość tego folderu (Add file → Upload files). Folder `.github` utwórz ręcznie, jeśli się nie wgra:
   Add file → Create new file → nazwa `.github/workflows/ogloszenia.yml` → wklej zawartość pliku.
3. Settings → Pages → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)` → Save.
4. Zakładka Actions → „Pobierz ogłoszenia parafialne" → Run workflow (pierwsze ręczne pobranie).
   Potem uruchamia się samo co 3 godziny.
5. Adres aplikacji: `https://TWOJ-LOGIN.github.io/lso-mbr/`

## Ważne
- Muzyka (`music/`): wgrywaj tylko nagrania, do których parafia ma prawa. Repozytorium jest publiczne.
- Skrypt pomija wzmianki o zmarłych parafianach (patrz `scripts/fetch_ogloszenia.py`, linia `SKIP`).
- Jeśli GitHub wyłączy harmonogram po długiej bezczynności, kliknij „Enable workflow" w zakładce Actions.
