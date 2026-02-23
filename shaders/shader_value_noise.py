import numpy as np
from shaders.shader_noise import *
from shaders.utils import lerp

def smoothstep(t):
    return t * t * (3 - 2 * t)

def shader_value_noise(x, y, t):
    x *= 10
    y *= 10

    ipos_x = np.floor(x)
    ipos_y = np.floor(y)
    fpos_x = x - ipos_x
    fpos_y = y - ipos_y

    # values in the corners
    v00 = noise(ipos_x, ipos_y)
    v10 = noise(ipos_x + 1, ipos_y)
    v01 = noise(ipos_x, ipos_y + 1)
    v11 = noise(ipos_x + 1, ipos_y + 1)

    # smoothing
    sx = smoothstep(fpos_x)
    sy = smoothstep(fpos_y)

    # ix0 = lerp(v00, v10, sx)
    # ix1 = lerp(v01, v11, sx)
    # n = lerp(ix0, ix1, sy)

    ix0 = lerp(v00, v10, fpos_x)
    ix1 = lerp(v01, v11, fpos_x)
    n = lerp(ix0, ix1, fpos_y)

    return n, n, n