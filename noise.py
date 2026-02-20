import math
import tkinter as tk


def draw(shader, width, height):
    image = bytearray((0, 0, 0) * width * height)
    for y in range(height):
        for x in range(width):
            pos = (width * y + x) * 3
            color = shader(x / width, y / height)
            normalized = [max(min(int(c * 255), 255), 0) for c in color]
            image[pos:pos + 3] = normalized
    header = bytes(f'P6\n{width} {height}\n255\n', 'ascii')
    return header + image


def main(shader):
    label = tk.Label()
    img = tk.PhotoImage(data=draw(shader, 256, 256)).zoom(2, 2)
    label.pack()
    label.config(image=img)
    tk.mainloop()

def fract(n: float) -> float:
    return n - math.floor(n)

def lerp(a, b, t):
    return a + t * (b - a)

def shader_noise(x, y):
    f1 = lambda x: fract(math.sin(123.456*x) * 437.123)
    f2 = lambda x: f1(math.floor(x))
    f3 = lambda x: 8*f2(x) + 4*(f2(2*x)) + 8*f2(4*x)# + 5*math.sin(x)
    f4 = lambda x: 16*f2(f3(6*x)) + 2*f2(f3(4*x)) + 8*f2(f3(6*x))

    value_x = f4(256*x)
    value_y = f4(256*y)
    value = (value_x + value_y) / 2.0
    value_normalized = value / 20.0

    return value_normalized, value_normalized, value_normalized

def shader_noise_better(x, y):
    def hash1d(v):
        f1 = lambda v: fract(math.sin(123.456*v) * 437878.123+48)
        f2 = lambda v: fract(math.sin(678.345*v) * 7859.123)
        return fract(f1(v) + f2(v))

    def noise2d(x, y):
        ix = math.floor(x)
        iy = math.floor(y)
        fx = fract(x)
        fy = fract(y)

        a = hash1d(ix + iy * 57)
        b = hash1d(ix + 1 + iy * 57)
        c = hash1d(ix + (iy + 1) * 57)
        d = hash1d(ix + 1 + (iy + 1) * 57)

        # Интерполяция по x
        ab = lerp(a, b, math.sin(fx))
        cd = lerp(c, d, math.cos(fx))

        # Интерполяция по y
        result = lerp(ab, cd, math.sin(hash1d(fy)))

        return result

    value = noise2d(256 * x, 256 * y)
    return value, value, value

if __name__ == '__main__':
    main(shader_noise_better)
    # main(shader_noise)