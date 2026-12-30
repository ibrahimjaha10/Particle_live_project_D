# Architektur

```mermaid
classDiagram
    class SimulationConfig {
        int n_particles
        int n_types
        float world_size
        float interaction_range
        float repulsion_range
        float repulsion_strength
        float friction
        float dt
        float noise
        int seed
        list matrix
        check()
    }

    class Simulation {
        SimulationConfig config
        ndarray positions
        ndarray velocities
        ndarray types
        ndarray matrix
        Generator rng
        new_matrix()
        reset()
        step()
        compute_accelerations()
    }

    class forces {
        <<Modul>>
        force(distance, attraction, config)
        forces_for_distances(distances, attractions, config)
    }

    class world {
        <<Modul>>
        wrap(positions, world_size)
        shortest_difference(difference, world_size)
        shortest_differences(differences, world_size)
    }

    class Viewer {
        Simulation simulation
        ndarray colors
        particle_colors()
        draw()
        on_timer(event)
    }

    class viewer {
        <<Modul>>
        show(simulation)
    }

    class VisPy {
        <<Bibliothek>>
    }

    class cli {
        <<Modul>>
        main(arguments)
    }

    class benchmark_simulation {
        <<Skript>>
        main()
    }

    Simulation --> SimulationConfig
    Simulation ..> forces : compute_accelerations() ruft forces_for_distances()
    Simulation ..> world : step() ruft wrap(), compute_accelerations() ruft shortest_differences()
    Viewer --> Simulation : on_timer() ruft step(), draw() liest positions, particle_colors() liest types
    Viewer ..> VisPy : draw() zeichnet die Punkte
    viewer ..> Viewer : show() erzeugt
    cli ..> SimulationConfig : main() erzeugt aus den Argumenten
    cli ..> Simulation : main() ruft step() ohne Fenster
    cli ..> viewer : main() startet das Fenster
    benchmark_simulation ..> Simulation : main() ruft step() ohne Fenster

    note for SimulationConfig "alle Parameter an einer Stelle"
    note for Simulation "hält den Zustand und rechnet einen Schritt"
    note for Viewer "zeigt den Zustand, rechnet keine Physik"
    note for cli "Kommandozeile, Start mit oder ohne Fenster"
    note for benchmark_simulation "misst die Laufzeit ohne Fenster"
```

## Designentscheidungen

| Datum | Entscheidung | Grund |
|---|---|---|
| 01.12.2026 | Zustand als NumPy-Arrays in `Simulation`, kein Objekt pro Partikel und keine eigene Klasse `ParticleState` | später schneller rechnen, eine Stelle für den Zustand |
| 01.12.2026 | Wrap-around als Rand | keine Ecken, an denen sich Partikel sammeln |
| 01.12.2026 | VisPy für das Fenster | Empfehlung aus der Aufgabe, schnell bei vielen Punkten |