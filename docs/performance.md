# Performance-Baseline

Messung von `Simulation.step()` vor der Optimierung (Issue #17).

## System

- Datum: 23.12.2026
- Commit:`77720c5`
- Python: 3.13.14
- OS: Windows-11-10.0.26300-SP0
- CPU: Intel64 Family 6 Model 186 Stepping 2, GenuineIntel

## Wie gemessen wurde

- Skript: `uv run python benchmarks/benchmark_simulation.py`
- Einstellungen: `seed=42`, `warmup_steps=1`, `measured_steps=3`
- Gestoppt wurde jeweils ein einzelner `sim.step()`-Aufruf mit `time.perf_counter()`

## Ergebnisse

| N | Median (ms) | Mittel (ms) | Schritte/s | Messzeit (s) | Faktor (Median) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 250 | 193,1 | 190,3 | 5,18 | 0,57 | - |
| 500 | 630,6 | 661,9 | 1,59 | 1,99 | ~3,27× |
| 1000 | 2300,2 | 2401,3 | 0,43 | 7,20 | ~3,65× |
| 2000 | 8941,2 | 8907,3 | 0,11 | 26,72 | ~3,89× |

## Was auffällt

- Bei jeder Verdopplung von `N` nähert sich der Faktor immer weiter 4× an (`3,27×` -> `3,65×` -> `3,89×`). Das passt zum `O(N²)`-Verhalten durch die Berechnung aller Partikelpaare.
- Von 250 auf 2000 Partikel (8× mehr) dauert ein Schritt rund 46,3× so lange.
- Schon bei 1000 Partikeln ist man bei unter 0,5 Schritten pro Sekunde, bei 2000 bei etwa 0,11 Schritten/s. Für eine flüssige Live-Darstellung ist das noch viel zu langsam.
- Diese Werte dienen später als Vergleich, wenn in Phase 4 optimiert wird (z. B. mit NumPy).