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

## Profiling der Baseline (Issue #18)

```bash
uv run python -m cProfile -s tottime -m particle_life --particles 300 --steps 5 --seed 42
```

Gekürzte Ausgabe (Referenzmessung von Marlon, MacBook Air M2, zweiter Lauf):

```text
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        5    0.635    0.127    0.847    0.169 simulation.py:58(compute_accelerations)
   897000    0.153    0.000    0.153    0.000 world.py:11(shortest_difference)
   448500    0.030    0.000    0.030    0.000 forces.py:6(force)
   448501    0.029    0.000    0.029    0.000 {built-in method math.sqrt}
```

- Die fünf Schritte dauern rund 0,85 s, und praktisch die ganze Zeit steckt in `compute_accelerations`.
- Der größte Teil davon ist die Methode selbst (`tottime` 0,635 s), also die zwei Python-Schleifen mit dem Zugriff auf einzelne Array-Einträge.
- `force` kostet wenig, wird aber 448.500-mal aufgerufen: 5 Schritte mal 300 Partikel mal 299 Partner.

Plan: Die Schleifen verschwinden, wenn wir alle Paare auf einmal mit NumPy rechnen. Dafür brauchen Kraft und Abstand je eine Version für Arrays.

## Optimierung 1: NumPy statt Python-Schleifen (Issue #19)

`compute_accelerations` rechnet jetzt alle Paare auf einmal mit Arrays der Form `(N, N)`. Dafür gibt es `forces_for_distances` und `shortest_differences` als Array-Versionen. Die Tests zu Szenarien, Stabilität und `step()` sind unverändert grün, die Physik ist dieselbe.

```bash
uv run python benchmarks/benchmark_simulation.py --steps 5
```

Vorher und nachher auf demselben Gerät gemessen (Yassines MacBook Pro, nicht das Referenzgerät, vorher mit `--steps 3`):

| N | vorher (min ms) | nachher (min ms) | Faktor |
| ---: | ---: | ---: | ---: |
| 250 | 56,3 | 1,3 | ~43× |
| 500 | 226,0 | 5,0 | ~45× |
| 1000 | 902,3 | 21,1 | ~43× |
| 2000 | 3610,7 | 79,2 | ~46× |

1000 Partikel schaffen jetzt etwa 47 Schritte pro Sekunde, vorher war es rund einer. Die Laufzeit wächst aber weiter mit N mal N: Bei doppelt so vielen Partikeln dauert ein Schritt immer noch rund viermal so lange.
