# Performance-Baseline

Messung von `Simulation.step()` vor der Optimierung (Issue #17).

## System

- Datum: 28.12.2026
- Commit: `ae7c93f`
- Python: 3.13.14
- NumPy: 2.5.5
- OS: Windows-11-10.0.26300-SP0
- CPU: Intel64 Family 6 Model 186 Stepping 2, GenuineIntel

## Wie gemessen wurde

- Skript: `uv run python benchmarks/benchmark_simulation.py`
- Einstellungen: `seed=42`, `warmup=1`, `steps=3`, `repeat=3`
- Jede Größe wird dreimal neu gestartet; `min` ist der kleinste Durchschnitt pro Schritt über alle Läufe (`timeit`-Prinzip), gemessen mit `time.perf_counter()`

## Ergebnisse

| N | min (ms) | median (ms) | mean (ms) | Schritte/s | Messzeit (s) | Faktor (min) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 250 | 139,9 | 141,9 | 152,9 | 7,15 | 1,38 | - |
| 500 | 616,5 | 718,4 | 711,0 | 1,62 | 6,40 | ~4,41× |
| 1000 | 2338,2 | 2435,4 | 3101,1 | 0,43 | 27,91 | ~3,79× |
| 2000 | 9187,5 | 10330,1 | 10696,1 | 0,11 | 96,27 | ~3,93× |

## Was auffällt

- Bei jeder Verdopplung von `N` geht der Faktor auf Basis von `min` nah an 4× ran (`4,41×` -> `3,79×` -> `3,93×`). Das passt zum `O(N²)`-Verhalten durch die Berechnung aller Partikelpaare.
- Von 250 auf 2000 Partikel (8× mehr) dauert ein Schritt rund 65,7× so lange (theoretisch 64×).
- Bei `N=1000` und `N=2000` liegen `mean` und `median` spürbar über `min` (z. B. `3101,1 ms` vs. `2338,2 ms` bei `N=1000`). Der `min`-Wert filtert kurze Ausreißer durch Hintergrundlast raus.
- Schon bei 1000 Partikeln schafft ein Schritt unter 0,5 Schritte/s, bei 2000 etwa 0,11 Schritte/s. Für eine flüssige Darstellung ist das noch deutlich zu langsam.
- Diese Werte dienen später als Vergleich für die optimierte Version (z. B. mit NumPy).