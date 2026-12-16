# Simulationsmodell

Hier steht, wie unsere Simulation rechnet. Der Code dazu liegt in
`forces.py`, `world.py` und `simulation.py`.

## Parameter

Alle Parameter stehen in `SimulationConfig` (`config.py`).

| Parameter | Standard | Bedeutung |
|---|---|---|
| `n_particles` | 1000 | Anzahl Partikel |
| `n_types` | 4 | Anzahl Partikeltypen |
| `world_size` | 1.0 | Seitenlänge der quadratischen Welt |
| `interaction_range` | 0.05 | ab diesem Abstand gibt es keine Kraft mehr |
| `repulsion_range` | 0.015 | unter diesem Abstand stoßen sich alle Partikel ab |
| `repulsion_strength` | 10.0 | Stärke dieser Abstoßung bei Abstand 0 |
| `friction` | 10.0 | Reibung, bremst die Partikel in jedem Schritt |
| `dt` | 0.01 | Zeitschritt |
| `noise` | 0.0 | Stärke einer zufälligen Bewegung |
| `seed` | `None` | Startwert für den Zufall, gleicher Seed gibt gleichen Lauf |
| `matrix` | `None` | eigene Interaktionsmatrix, sonst zufällig zwischen -1 und 1 |

## Kraft zwischen zwei Partikeln

`d` ist der Abstand, `a` der Wert aus der Matrix für die beiden Typen.
Positiv heißt Anziehung, negativ heißt Abstoßung.

| Abstand | Kraft |
|---|---|
| `d < repulsion_range` | `-repulsion_strength * (1 - d / repulsion_range)` |
| `repulsion_range <= d < interaction_range` | `a * sin(pi * t)` mit `t = (d - repulsion_range) / (interaction_range - repulsion_range)` |
| `d >= interaction_range` | `0` |

Warum so:

- Sehr nahe Partikel stoßen sich immer ab. Sonst würden sie aufeinander
  fallen, und bei Abstand 0 gibt es keine Richtung mehr.
- Die Abstoßung ist bei Abstand 0 höchstens `repulsion_strength`. Es gibt also
  keine riesigen Kräfte, die die Simulation instabil machen.
- Die Sinuskurve beginnt und endet bei 0. Die Kraft springt deshalb nicht,
  wenn ein Partikel in die Reichweite hinein- oder herausfliegt.
- Die Matrix muss nicht symmetrisch sein: Typ A kann Typ B anziehen, während
  B vor A flieht.

## Ein Simulationsschritt

`Simulation.step()` macht in dieser Reihenfolge:

1. Für jedes Partikel die Kräfte aller anderen aufsummieren
   (`compute_accelerations`).
2. Reibung: `velocity = velocity * (1 - friction * dt)`.
3. Kraft wirken lassen: `velocity = velocity + acceleration * dt`.
4. Wenn `noise > 0`: einen kleinen zufälligen Stoß addieren.
5. Bewegen: `position = position + velocity * dt`.
6. Rand behandeln (siehe unten).

## Rand: Wrap-around

Die Welt hat keine Wände. Wer rechts hinausfliegt, kommt links wieder herein,
genauso oben und unten (`wrap` in `world.py`).

Auch die Abstände rechnen wir über den Rand: Zwei Partikel bei `x = 0.99` und
`x = 0.02` sind nur `0.03` voneinander entfernt (`shortest_difference`).
Deshalb darf `interaction_range` höchstens halb so groß sein wie die Welt.

Getestet in `tests/test_world.py` und `tests/test_scenarios.py`.