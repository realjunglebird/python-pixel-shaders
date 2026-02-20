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


# ===============================
# ШУМ (hash noise)
# ===============================

def noise(x, y):
    # обычный псевдослучайный шум без random
    # детерминированный, без состояния
    return (math.sin(x * 12.9898 + y * 78.233) * 43758.5453) % 1.0


# ===============================
# SHADER
# ===============================

def shader(x, y):
    n = noise(x, y)
    return n, n, n   # grayscale noise


main(shader)