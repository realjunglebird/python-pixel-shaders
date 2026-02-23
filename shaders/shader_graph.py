from shaders.utils import *

def shader_curve(x, y, t):
    amplitude = 1.0
    frequency = 1.0

    y = np.sin(x*frequency)
    tm = 0.01*(-t*130.0)

    y += np.sin(x * frequency * 2.1 + tm) * 4.5
    y += np.sin(x * frequency * 1.72 + t * 1.121) * 4.0
    y += np.sin(x * frequency * 2.221 + t * 0.437) * 5.0
    y += np.sin(x * frequency * 3.1122 + t * 4.269) * 2.5
    y *= amplitude * 0.06

def shader_sin(X, Y, t):
    # X, Y ∈ [0,1]
    # перевод в [-1,1]
    Xn = X * 2 - 1
    Yn = Y * 2 - 1

    # формула кривой
    curve_y = np.sin(3 * Xn + t)
    thickness = 0.02

    # расстояние до кривой
    dist = np.abs(Yn - curve_y)

    # маска линии
    mask = dist < thickness   # bool array

    # фон
    r = np.zeros_like(X)
    g = np.zeros_like(X)
    b = np.zeros_like(X)

    # линия
    r[mask] = 1.0
    g[mask] = 1.0
    b[mask] = 1.0

    return r, g, b