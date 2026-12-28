# Performance-Baseline

Messung von `Simulation.step()` vor der Optimierung (Issue #17).

## System (Referenzmessung)

- Datum: 28.12.2026
- Gemessen von: Marlon (`@MarlonMerten`)
- Gerät: MacBook Air (Apple M2, 8 GB RAM)
- Commit: `e0a00b8`
- Python: 3.13.16
- NumPy: 2.5.5
- OS: macOS-26.6.2-arm64-arm-64bit-Mach-O
- CPU: arm

## Wie gemessen wurde

- Skript: `uv run python benchmarks/benchmark_simulation.py --steps 3`
- Einstellungen: `seed=42`, `warmup=1`, `steps=3`, `repeat=3`
- Jede Größe wird dreimal neu gestartet; `min` ist der kleinste Durchschnitt pro Schritt über alle Läufe (`timeit`-Prinzip), gemessen mit `time.perf_counter()`
- Der Median wird ebenfalls aus den Lauf-Durchschnitten berechnet, damit `min` nicht größer als `median` werden kann

## Ergebnisse

| N | min (ms) | median (ms) | mean (ms) | Schritte/s | Messzeit (s) | Faktor (min) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 250 | 73,8 | 75,6 | 77,2 | 13,56 | 0,70 | - |
| 500 | 294,8 | 295,4 | 295,3 | 3,39 | 2,66 | ~3,99× |
| 1000 | 1185,5 | 1186,9 | 1214,1 | 0,84 | 10,93 | ~4,02× |
| 2000 | 4762,9 | 4932,0 | 4885,8 | 0,21 | 43,97 | ~4,02× |

## Was auffällt

- Bei jeder Verdopplung von `N` vervierfacht sich die `min`-Laufzeit nahezu exakt (`3,99×` -> `4,02×` -> `4,02×`). Das bestätigt das `O(N²)`-Verhalten durch die Berechnung aller Partikelpaare.
- Von 250 auf 2000 Partikel (8× mehr) dauert ein Schritt rund 64,5× so lange (theoretisch 64×).
- Die Messwerte liegen eng beieinander — `min`, `median` und `mean` weichen bei allen Größen kaum voneinander ab.
- Bei 1000 Partikeln schafft ein Schritt unter 1 Schritt/s (`0,84`), bei 2000 nur noch `0,21` Schritte/s. Für eine flüssige Darstellung ist das noch deutlich zu langsam.
- Diese Werte dienen später als Referenz für den Vergleich mit der optimierten Version (z. B. mit NumPy) auf derselben Hardware.