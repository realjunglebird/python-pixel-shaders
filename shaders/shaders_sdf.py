from shaders.utils import *

def sdf_sphere(x, y, z=0, r=0.3):
    return np.sqrt(x**2 + y**2 + z**2) - r

def shader_sdf_sphere(x, y, t):
    center_x, center_y = x-0.5, y-0.5
    d = sdf_sphere(x - 0.5, y - 0.5)
    return d > 0, abs(d) * 3, np.zeros_like(d)