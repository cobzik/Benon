# Benon – materiały do social mediów

Gotowe filmy pionowe (1080×1920) na TikTok, Instagram Reels i Facebook Reels.
Każda realizacja ma własny folder: film, okładkę, gotowe opisy z hashtagami i oryginalne materiały z budowy.

| Data | Realizacja | Film | Długość | Gdzie publikować |
|---|---|---|---|---|
| 20.11.2026 | Płyta fundamentowa 400 m², okolice Sochaczewa | `benon_sochaczew_400m2.mp4` | 23 s | TikTok, Instagram, Facebook |
| 24.11.2026 | STP Mory: 45 000 m² posadzek DST dla metra | `benon_stp-mory_45000m2.mp4` | 17 s | TikTok, Instagram, Facebook |
| 24.11.2026 | STP Mory: obiekt 220 m przed betonowaniem | `benon_stp-mory_220m.mp4` | 14 s | TikTok, Instagram, Facebook |
| 08.12.2026 | Beton architektoniczny zewnętrzny (chodnik, taras) | `benon_beton-architektoniczny.mp4` | 15 s | TikTok, Instagram, Facebook |
| 08.12.2026 | Magazyn wysokiego składowania: posadzka i ochrona regałów | `benon_magazyn.mp4` | 19 s | TikTok, Instagram, Facebook |
| 05.12.2026 | Betonowanie dużej posadzki pompą, dylatacje Conecto | `benon_betonowanie-pompa.mp4` | 24 s | TikTok, Instagram, Facebook |

## Karuzele zdjęć (zwykłe posty, 1080×1350)

| Realizacja | Folder | Slajdy |
|---|---|---|
| STP Mory (45 000 m² + obiekt 220 m) | `2026-11-24_stp-mory_posadzki-45000m2/karuzela/` | 6 |
| Sochaczew 400 m² | `2026-11-20_sochaczew_plyta-400m2/karuzela/` | 4 |
| Beton architektoniczny | `2026-12-08_beton-architektoniczny/karuzela/` | 4 |
| Magazyn wysokiego składowania | `2026-12-08_magazyn-wysokiego-skladowania/karuzela/` | 5 |
| Betonowanie pompą, dylatacje Conecto | `2026-12-05_betonowanie-pompa-dylatacje/karuzela/` | 7 |

Slajdy wgrywa się w kolejności 01, 02, 03… Ostatni slajd to zawsze plansza z danymi firmy.

## Struktura

```
social/
├── README.md                              ← ten spis
├── OPISY_WSZYSTKIE.md                     ← wszystkie opisy w jednym miejscu
├── 2026-11-20_sochaczew_plyta-400m2/
│   ├── benon_sochaczew_400m2.mp4          ← film (TikTok / Reels)
│   ├── okladka_sochaczew_400m2.jpg        ← okładka
│   ├── OPISY.md                           ← opisy i hashtagi
│   └── materialy/                         ← oryginalne nagranie z placu
├── 2026-11-24_stp-mory_posadzki-45000m2/
│   ├── benon_stp-mory_45000m2.mp4
│   ├── okladka_stp-mory_45000m2.jpg
│   ├── OPISY.md
│   └── materialy/                         ← 9 zdjęć gotowych hal
├── 2026-11-24_stp-mory_hala-220m/
│   ├── benon_stp-mory_220m.mp4
│   ├── okladka_stp-mory_220m.jpg
│   ├── OPISY.md
│   └── materialy/                         ← zdjęcie hali przed betonowaniem
├── 2026-12-08_beton-architektoniczny/
│   ├── benon_beton-architektoniczny.mp4
│   ├── okladka_beton-architektoniczny.jpg
│   ├── OPISY.md
│   └── materialy/                         ← zdjęcia chodnika i tarasu
├── 2026-12-05_betonowanie-pompa-dylatacje/
│   ├── benon_betonowanie-pompa.mp4
│   ├── okladka_betonowanie-pompa.jpg
│   ├── karuzela/                          ← slajdy 01–07
│   ├── OPISY.md
│   └── materialy/                         ← 4 zdjęcia + nagranie
├── 2026-12-08_magazyn-wysokiego-skladowania/
│   ├── benon_magazyn.mp4
│   ├── okladka_magazyn.jpg
│   ├── karuzela/                          ← slajdy 01–05
│   ├── OPISY.md
│   └── materialy/                         ← zdjęcia hali i odbojnicy
└── _narzedzia/                            ← silnik montażu (dla Claude / technicznie)
```

## Kolejność publikacji (propozycja)

1. **STP Mory 45 000 m²**: najmocniejsza realizacja, buduje wiarygodność.
2. **STP Mory 220 m**: druga część serii o metrze, „od kulis”.
3. **Sochaczew 400 m²**: pokazuje, że firma robi też mniejsze obiekty.

Odstęp 2–3 dni między filmami.

## Styl serii

- Logo Benon w lewym górnym rogu, żółte akcenty w kolorze kurtek firmowych.
- Napisy i logo poza strefami przycisków TikToka i Instagrama.
- Teksty: same fakty (metraże, czasy, technologia, lokalizacja), w opisach krótkie wyjaśnienia „Warto wiedzieć”.
- Na końcu każdego filmu plansza: logo, „Jesteśmy na rynku od 2000 roku”, „Działamy na terenie całej Polski”, www.benon.com.pl, tel. 781 555 519.
- Praca lokalna na Macu: patrz `PRACA_LOKALNA.md`.
- Muzyka: sama spokojna melodia, własna, bez praw autorskich, więc można ją promować płatnie.

## Nowy film

Wyślij Claude nagranie lub zdjęcia z budowy z krótkim opisem (co, gdzie, ile m², ile godzin, kto dostarczył beton).
Nowy projekt powstaje w `_narzedzia/` jako kolejny skrypt w tym samym stylu.
