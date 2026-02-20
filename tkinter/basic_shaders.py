import math
import time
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
    t0 = time.perf_counter()
    img = tk.PhotoImage(data=draw(shader, 256, 256)).zoom(2, 2)
    t1 = time.perf_counter()
    print(f"Render time: {(t1 - t0) * 1000:.2f} ms")
    label.pack()
    label.config(image=img)
    tk.mainloop()


def shader_black_square(x, y):
    if 0.2 < x < 0.8 and 0.2 < y < 0.8:
        return 0, 0, 0
    return 1, 1, 1

def shader_sphere(x, y):
    x_center = 0.5
    y_center = 0.5
    radius = 0.4

    a = ((x - 0.53) ** 2 + (y - 0.53) ** 2) / radius ** 2
    b = ((x - 0.47) ** 2 + (y - 0.47) ** 2) / radius ** 2

    return 1-a, 1-b, 0


if __name__ == '__main__':
    main(shader_sphere)