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


def sphere(x, y, z=0, r=0.2):
    return math.sqrt(x**2 + y**2 + z**2) - r

def box(x, y, size):
    half = size / 2

    dx = abs(x) - half
    dy = abs(y) - half

    outside_dist = math.sqrt(max(dx, 0)**2 + max(dy, 0)**2)
    inside_dist = min(max(dx, dy), 0)

    return outside_dist + inside_dist

def union(a, b):
    return min(a, b)

def intersect(a, b):
    return max(a, b)

def difference(fig1, fig2):
    return max(fig1, -fig2)

def sdf_func(x, y):
    return union(union(sphere(x, y, r=0.3), sphere(x-0.2, y+0.25, r=0.15)), sphere(x+0.2, y+0.25, r=0.15))

def shader(x, y):
    center_x, center_y = x-0.5, y-0.5
    d = sdf_func(x - 0.5, y - 0.5)
    return d > 0, abs(d) * 3, 0

main(shader)