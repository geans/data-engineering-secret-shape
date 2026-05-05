import numpy as np
import random
from time import time

class FlowerGenerator:
    def __init__(self, total_points=120, petals=10):
        self.t = np.linspace(0, 2 * np.pi, total_points)
        self.total_points = total_points
        self.petals = petals
        self.index = 0

    async def next_point(self):
        index = int(time() % self.total_points)
        t = self.t[index]

        # Equação de flor em coordenadas polares
        # r = cos(petals/2 * t) cria pétalas simétricas
        r = np.cos(self.petals / 2 * t)

        # Converter polar → cartesiano
        x = r * np.cos(t)
        y = r * np.sin(t)

        # Normalizar para 1..100
        x = (x + 1) / 2 * 99 + 1
        y = (y + 1) / 2 * 99 + 1

        # Ruído
        noise_x = random.uniform(-2.0, 2.0)
        noise_y = random.uniform(-2.0, 2.0)

        x += noise_x
        y += noise_y

        # Avançar índice
        self.index = (self.index + 1) % self.total_points

        return {
            "x": round(float(x), 3),
            "y": round(float(y), 3)
        }
