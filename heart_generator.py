import numpy as np
import random
from time import time

class HeartGenerator:
    def __init__(self, total_points=120):
        self.t = np.linspace(0, 2*np.pi, total_points)
        self.index = 0
        self.total_points = total_points

    def next_point(self):
        index = int(time() % self.total_points)
        t = self.t[index]

        # Equação clássica do coração
        x = 16 * np.sin(t)**3
        y = (13 * np.cos(t)
             - 5 * np.cos(2*t)
             - 2 * np.cos(3*t)
             - np.cos(4*t))

        # normalizar para 1..100
        x = (x + 16) / 32 * 99 + 1
        y = (y + 17) / 34 * 99 + 1

        # ruído
        noise_x = random.uniform(-3.5, 3.5)
        noise_y = random.uniform(-3.5, 3.5)

        x += noise_x
        y += noise_y

        # avançar índice
        self.index = (self.index + 1) % self.total_points

        return {
            "x": round(float(x), 3),
            "y": round(float(y), 3)
        }