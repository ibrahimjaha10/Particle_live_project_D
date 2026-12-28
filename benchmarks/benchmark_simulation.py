"""Einfacher Benchmark für Simulation.step()."""

import argparse
import platform
import statistics
import time
from importlib.metadata import PackageNotFoundError, version

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation


def main() -> None:
    """Führt den Benchmark für die angegebenen Partikelzahlen aus."""
    parser = argparse.ArgumentParser(description="Benchmark für Simulation.step().")
    parser.add_argument(
        "--sizes",
        nargs="+",
        type=int,
        default=[250, 500, 1000, 2000],
        help="Partikelzahlen, die gemessen werden sollen.",
    )
    parser.add_argument(
        "--steps",
        type=int,
        default=3,
        help="Anzahl gemessener Schritte pro Lauf.",
    )
    parser.add_argument(
        "--warmup",
        type=int,
        default=1,
        help="Anzahl Aufwärm-Schritte pro Lauf.",
    )
    parser.add_argument(
        "--repeat",
        type=int,
        default=3,
        help="Wie oft jede Größe neu gestartet wird.",
    )
    args = parser.parse_args()

    if any(n < 1 for n in args.sizes):
        parser.error("--sizes muss positive Zahlen enthalten.")
    if args.steps < 1 or args.repeat < 1:
        parser.error("--steps und --repeat müssen mindestens 1 sein.")
    if args.warmup < 0:
        parser.error("--warmup darf nicht negativ sein.")

    seed = 42
    try:
        numpy_version = version("numpy")
    except PackageNotFoundError:
        numpy_version = "nicht installiert"

    print("Python:", platform.python_version())
    print("NumPy:", numpy_version)
    print("System:", platform.platform())
    print("CPU:", platform.processor())
    print(f"Seed={seed}, Warmup={args.warmup}, Steps={args.steps}, Repeat={args.repeat}")
    print()

    for n in args.sizes:
        run_avgs = []
        all_times = []

        # Jede Größe mehrmals neu starten (wie timeit.repeat)
        for _ in range(args.repeat):
            config = SimulationConfig(n_particles=n, seed=seed)
            sim = Simulation(config)

            # Aufwärmen, wird nicht mitgezählt
            for _ in range(args.warmup):
                sim.step()

            times = []
            for _ in range(args.steps):
                start = time.perf_counter()
                sim.step()
                end = time.perf_counter()
                times.append(end - start)

            run_avgs.append(sum(times) / len(times))
            all_times.extend(times)

        # Kleinster Durchschnitt pro Schritt über alle Läufe (timeit-Prinzip)
        min_s = min(run_avgs)
        median_s = statistics.median(all_times)
        mean_s = sum(all_times) / len(all_times)
        total_s = sum(all_times)
        steps_per_s = 1 / min_s

        # Direkt ausgeben, sonst sieht man bei großen N lange nichts
        print(
            f"N={n}: min={min_s * 1000:.1f} ms, "
            f"median={median_s * 1000:.1f} ms, "
            f"mean={mean_s * 1000:.1f} ms, "
            f"steps/s={steps_per_s:.2f}, "
            f"gesamt={total_s:.2f} s",
            flush=True,
        )


if __name__ == "__main__":
    main()
