# brag-plan — budzetpolski.com

Skill: /brag → /brag-slim (Opus 5.5). Format: landscape 1920×1080, 30 fps. Duration: 22 s.
Tone: `polished` z odrobiną `app-store` — spokojna elegancja strony (Apple minimal, ciepłe tło), ale żywe przejścia.

## Odpowiedzi (rubric)
- **Co to?** Interaktywny budżet państwa polskiego 2011–2027: wydatki, dochody, deficyt, w prostym widoku dla każdego.
- **Dla kogo?** Dla każdego, kto płaci podatki i chce wiedzieć, gdzie idą pieniądze. Dziennikarze, studenci, wyborcy.
- **Co wyróżnia?** Dane prosto z ustawy budżetowej, pokazane jak w aplikacji Apple: mapa, przepływ, kalkulator „Twoje podatki”.
- **Najmocniejsze zdanie:** „918,9 mld zł. Tyle państwo planuje wydać w 2026 roku.”
- **Hak wizualny:** ogromna liczba 918,9 liczona od zera.
- **Prawdziwe UI:** strona główna, mapa wydatków + karta działu 753, przepływ (Sankey), kalkulator podatków z wpisywaniem kwoty.
- **Podpis do posta:** zob. share-copy.txt.

Wszystkie liczby i zdania pochodzą z samej strony (z jej plików danych). Brak danych osobowych.

## Identyfikacja
Tło #F4F2ED, karty #FFFFFF, tekst #1D1D1F / #6E6E73, akcent #8A5A3B, deficyt #B0503A.
Fonty strony: Inter (nagłówki), Instrument Serif italic (słowo-akcent), IBM Plex Mono (etykiety).
Logo: /logo.svg (Terra Cracovianum).

## Muzyka
Własna, syntezowana: 120 BPM (beat 0,5 s, takt 2 s), C-dur, akordy Cmaj7 → Am7 → Fmaj7 → G6.
Miękka stopa, shaker, ciepły bas, „pianino” plucks. SFX w tej samej tonacji: tick przy liczniku i pisaniu,
klik kursora, miękki „whoosh” przed cięciem. Każde cięcie na beat.

## Storyboard
| # | Czas | Scena | Tekst na ekranie | Ruch / SFX |
|---|---|---|---|---|
| 1 Hook | 0,0–4,0 | Pusta, ciepła plansza | `BUDŻET POLSKI 2026 · PLAN Z USTAWY` · **918,9 mld zł** · *Tyle państwo planuje wydać w 2026 roku.* | Liczba liczy 0→918,9 (0,2–1,4 s), zdanie od 1,6 s. Tick przy liczeniu |
| 2 Reveal | 4,0–7,0 | Okno przeglądarki z prawdziwą stroną główną | `budzetpolski.com` · „918,9 mld zł wydatków, *rozłożone na czynniki pierwsze.*” | Okno wjeżdża od dołu, powolny zoom |
| 3 Mapa | 7,0–11,0 | Prawdziwa mapa wydatków → klik w „Ubezpieczenia społeczne” → karta działu 753 | `MAPA WYDATKÓW` · Na co idą *pieniądze*? | Wipe mapy, kursor, klik 9,0 s, karta wysuwa się z prawej |
| 4 Przepływ | 11,0–15,0 | Prawdziwy Sankey | `PRZEPŁYW PIENIĘDZY` · Skąd przychodzą i dokąd *płyną*? · callout: **30 gr** z każdej wydanej złotówki trzeba pożyczyć. | Sankey odsłania się od lewej, puls na „Deficyt” |
| 5 Podatki | 15,0–19,0 | Prawdziwy kalkulator | `TWOJE PODATKI` · Ile to znaczy *dla mnie*? | Wpisywanie 5 → 50 → 500 → 5000 na ósemkach (stany z aplikacji) |
| 6 Outro | 19,0–22,0 | Logo + adres | **budzetpolski.com** · Dane prosto z ustawy budżetowej. · Stowarzyszenie Terra Cracovianum | Akord końcowy wybrzmiewa |

Suma: 4 + 3 + 4 + 4 + 4 + 3 = 22 s.
Przejścia: stagger (stare wychodzi 0,25 s, nowe wchodzi) — bez mętnych przenikań.
Plakat: ustabilizowana klatka sceny 4 (Sankey + callout) albo 3 (karta działu).
