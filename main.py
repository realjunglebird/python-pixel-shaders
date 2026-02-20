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
    root = tk.Tk()
    label = tk.Label()
    label.pack()

    k = 0.5

    def update():
        nonlocal k

        t = time.time()
        k = 0.5 + 0.5 * math.sin(t * 5)

        shader2 = lambda x, y: shader(x, y, k)

        img_data = draw(shader2, 256, 256)
        img = tk.PhotoImage(data=img_data).zoom(2)

        label.config(image=img)
        label.image = img

        root.after(100, update)

    # img = tk.PhotoImage(data=draw(shader, 256, 256)).zoom(2, 2)
    # label.config(image=img)
    update()
    root.mainloop()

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

# region PACMAN

def pacman_body(x, y):
    x_center = 0.5
    y_center = 0.5
    radius = 0.4

    llen = math.sqrt((x - x_center)**2 + (y - y_center)**2)
    if llen <= radius:
        return 1, 1, 0
    return 0, 0, 0

def pacman_eye(x, y):
    x_center = 0.65
    y_center = 0.25
    radius = 0.07
    llen = math.sqrt((x - x_center)**2 + (y - y_center)**2)
    if llen <= radius:
        return 0, 0, 0
    return 1, 1, 1

def pacman_mouth(x, y, k=0.5):
    center = {
        x: 0.5,
        y: 0.5,
    }

    b_top = center[y] - k*center[x]
    y_top = k*x + b_top

    b_bottom = center[y] + k*center[x]
    y_bottom = -k*x + b_bottom

    if y_bottom < y < y_top:
        return 0, 0, 0
    return 1, 1, 1

def shader_pacman(x, y, k=0.5):
    body = pacman_body(x, y)
    eye = pacman_eye(x, y)
    mouth = pacman_mouth(x, y, k)

    r = body[0] * eye[0] * mouth[0]
    g = body[1] * eye[1] * mouth[1]
    b = body[2] * eye[2] * mouth[2]

    return r, g, b

#endregion

if __name__ == '__main__':
    main(shader_pacman)