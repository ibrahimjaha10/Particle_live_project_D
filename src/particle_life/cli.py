"""Startet die Simulation über die Kommandozeile."""

import argparse
import time

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation


def main(arguments=None):
    """Liest die Argumente und startet die Simulation."""
    parser = argparse.ArgumentParser(description="Particle-Life-Simulation")
    parser.add_argument("--particles", type=int, default=1000, help="Anzahl Partikel")
    parser.add_argument("--types", type=int, default=4, help="Anzahl Typen")
    parser.add_argument("--steps", type=int, default=100, help="Anzahl Schritte")
    parser.add_argument("--seed", type=int, default=None, help="Seed für den zufälligen Start")
    args = parser.parse_args(arguments)

    config = SimulationConfig(n_particles=args.particles, n_types=args.types, seed=args.seed)
    simulation = Simulation(config)

    start = time.perf_counter()
    for _ in range(args.steps):
        simulation.step()
    duration = time.perf_counter() - start

    print(f"{args.steps} Schritte mit {args.particles} Partikeln in {duration:.2f} s")
    print(
        f"erstes Partikel jetzt bei x={simulation.positions[0, 0]:.4f}, "
        f"y={simulation.positions[0, 1]:.4f}"
    )
