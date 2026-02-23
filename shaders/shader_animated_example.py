from shaders.utils import *

def shader_animated_example(x, y, t):
    """
    x, y : numpy arrays (H, W)
    t    : float (time in seconds)
    """

    # центрирование координат
    cx = x - 0.5
    cy = y - 0.5

    # расстояние от центра
    r = np.sqrt(cx*cx + cy*cy)

    # волны
    waves = np.sin(10*r - t*3.0)

    # цветовые каналы
    red   = 0.5 + 0.5*np.sin(t + r*10)
    green = 0.5 + 0.5*np.sin(t*1.5 + x*10)
    blue  = 0.5 + 0.5*np.sin(t*2.0 + y*10 + waves)

    return red, green, blue