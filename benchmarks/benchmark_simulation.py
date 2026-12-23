"""Einfacher Benchmark für Simulation.step()."""

import platform
import statistics
import time

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation

particle_counts = [250, 500, 1000, 2000]
seed = 42
warmup_steps = 1
measured_steps = 3

print("Python:", platform.python_version())
print("System:", platform.platform())
print("CPU:", platform.processor())
print(f"Seed={seed}, Warmup={warmup_steps}, Messschritte={measured_steps}")
print()

for n in particle_counts:
    config = SimulationConfig(n_particles=n, seed=seed)
    sim = Simulation(config)

    # einmal aufwärmen, wird nicht mitgezählt
    for _ in range(warmup_steps):
        sim.step()

    times = []
    # jeden Schritt einzeln messen
    for _ in range(measured_steps):
        start = time.perf_counter()
        sim.step()
        end = time.perf_counter()
        times.append(end - start)

    median_s = statistics.median(times)
    mean_s = sum(times) / len(times)
    total_s = sum(times)
    steps_per_s = 1 / median_s

    # direkt ausgeben, sonst sieht man bei großen N lange nichts
    print(
        f"N={n}: median={median_s * 1000:.1f} ms, "
        f"mean={mean_s * 1000:.1f} ms, "
        f"steps/s={steps_per_s:.2f}, "
        f"gesamt={total_s:.2f} s",
        flush=True,
    )
