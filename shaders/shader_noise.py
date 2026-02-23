import numpy as np


def noise(x, y):
    return (np.sin(x * 12.9898 + y * 78.233) * 43758.5453123) % 1.0

def shader_noise(x, y, t):
    n = noise(x, y)
    return n, n, n