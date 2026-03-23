import matplotlib.pyplot as plt
import requests
from time import sleep

# Lib requeriment:
#   matplotlib
#   requests

xs = []
ys = []

while True:
    r = requests.get("http://localhost:8000/point").json()
    xs.append(r["x"])
    ys.append(r["y"])

    plt.scatter(xs, ys, color='red')
    plt.xlim(0, 100)
    plt.ylim(0, 100)
    plt.savefig("secret_shape.png", dpi=300)

    sleep(1)