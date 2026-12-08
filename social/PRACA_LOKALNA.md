# Benon – praca lokalna na Macu

Wszystko, co jest potrzebne do robienia rolek i karuzel, jest w tym repozytorium.
Po instalacji poniższych rzeczy pliki zapisują się bezpośrednio w folderach na Twoim komputerze.

## Jednorazowa instalacja (Terminal)

```bash
# 1. Narzędzia (Homebrew: https://brew.sh)
brew install ffmpeg python git

# 2. Repozytorium (folder ~/Benon)
cd ~ && git clone https://github.com/cobzik/Benon.git && cd Benon
git checkout claude/foundation-slab-content-irzf7z

# 3. Biblioteki Pythona
python3 -m pip install -r social/_narzedzia/requirements.txt
```

ffmpeg z Homebrew ma wbudowany vidstab (stabilizacja nagrań).

## Gdzie są pliki

Po klonowaniu wszystko leży w `~/Benon/social/`:
rolki (`*.mp4`), okładki, karuzele (`karuzela/`), opisy (`OPISY.md`),
oryginalne materiały (`materialy/`) i silnik montażu (`_narzedzia/`).

## Nowy film

W aplikacji Claude otwórz **nową sesję Claude Code w trybie lokalnym** w folderze `~/Benon`
i wyślij zdjęcia lub nagranie z opisem. Claude zapisze gotowe pliki w `~/Benon/social/<data>_<nazwa>/`.

Ręcznie, np.: `cd social/_narzedzia && python3 magazyn.py base export`
(pliki robocze trafiają do tymczasowego folderu; zmienna `BENON_WORK` zmienia jego położenie).

## Kopie zapasowe

`git add -A && git commit -m "..." && git push` – zapis na GitHubie.
