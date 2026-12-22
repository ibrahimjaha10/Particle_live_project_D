"""Fenster, das die laufende Simulation mit VisPy zeigt."""

import numpy as np
from vispy import app, scene

from particle_life.config import SimulationConfig
from particle_life.simulation import Simulation

# eine Farbe pro Typ (rot, grün, blau, gelb), Werte von 0 bis 1
COLORS = [
    (1.0, 0.3, 0.3, 1.0),
    (0.3, 1.0, 0.3, 1.0),
    (0.3, 0.5, 1.0, 1.0),
    (1.0, 0.9, 0.2, 1.0),
]


class Viewer:
    """Zeichnet die Partikel und ruft immer wieder step() auf."""

    def __init__(self, simulation):
        self.simulation = simulation
        size = simulation.config.world_size

        self.canvas = scene.SceneCanvas(
            title="Particle Life", size=(800, 800), bgcolor="black", show=True
        )
        view = self.canvas.central_widget.add_view()
        view.camera = scene.PanZoomCamera(rect=(0, 0, size, size), aspect=1)
        self.markers = scene.visuals.Markers(parent=view.scene)

        self.colors = self.particle_colors()
        self.draw()
        # interval=0 heißt: on_timer so oft wie möglich aufrufen
        self.timer = app.Timer(interval=0, connect=self.on_timer, start=True)

    def particle_colors(self):
        """Gibt ein Array mit einer RGBA-Farbe pro Partikel zurück."""
        colors = np.zeros((len(self.simulation.types), 4))
        for i in range(len(self.simulation.types)):
            colors[i] = COLORS[self.simulation.types[i]]
        return colors

    def draw(self):
        """Gibt die aktuellen Positionen an VisPy."""
        self.markers.set_data(
            self.simulation.positions, face_color=self.colors, size=5, edge_width=0
        )

    def on_timer(self, event):
        """Wird vom Timer aufgerufen: ein Schritt, dann neu zeichnen."""
        self.simulation.step()
        self.draw()


def show(simulation):
    """Öffnet das Fenster und läuft, bis es geschlossen wird."""
    viewer = Viewer(simulation)
    app.run()
    return viewer


if __name__ == "__main__":
    show(Simulation(SimulationConfig(n_particles=300, seed=1)))
