# Architektur

```mermaid
classDiagram
    class SimulationConfig {
        int n_particles
        int n_types
        float world_size
        float interaction_range
        float friction
        float dt
        float noise
        int seed
    }

    class Simulation {
        SimulationConfig config
        ndarray positions
        ndarray velocities
        ndarray types
        ndarray matrix
        step()
    }

    class forces {
        <<Modul>>
        force(distance, attraction)
    }

    class world {
        <<Modul>>
        wrap(positions, world_size)
    }

    class Viewer {
        Simulation simulation
        draw()
    }

    class cli {
        <<Modul>>
        main()
    }

    class benchmark_simulation {
        <<Skript>>
        main()
    }

    Simulation --> SimulationConfig
    Simulation ..> forces : Kräfte
    Simulation ..> world : Rand
    Viewer --> Simulation : step(), liest positions und types
    cli ..> Simulation : step() ohne Fenster
    cli ..> Viewer : startet das Fenster
    benchmark_simulation ..> Simulation : step() ohne Fenster
```

## Designentscheidungen

| Datum | Entscheidung | Grund |
|---|---|---|
| 01.12.2026 | Zustand als NumPy-Arrays in `Simulation`, kein Objekt pro Partikel und keine eigene Klasse `ParticleState` | später schneller rechnen, eine Stelle für den Zustand |
| 01.12.2026 | Wrap-around als Rand | keine Ecken, an denen sich Partikel sammeln |
| 01.12.2026 | VisPy für das Fenster | Empfehlung aus der Aufgabe, schnell bei vielen Punkten |
