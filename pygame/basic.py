import pygame
import time
import math

WIN_W, WIN_H = 512, 512
IMG_W, IMG_H = 256, 256
FPS = 60

def shader(x, y):
    return x, y, 0

def shader_sphere(x, y):
    radius = 0.4

    a = ((x - 0.53) ** 2 + (y - 0.53) ** 2) / radius ** 2
    b = ((x - 0.47) ** 2 + (y - 0.47) ** 2) / radius ** 2

    return 1-a, 1-b, 0

def draw(shader, width, height):
    image = bytearray(width * height * 3)

    w_inv = 1.0 / width
    h_inv = 1.0 / height

    pos = 0

    for y in range(height):
        fy = y * h_inv
        for x in range(width):
            fx = x * w_inv

            r, g, b = shader(fx, fy)

            vr = int(r * 255)
            vg = int(g * 255)
            vb = int(b * 255)

            if vr < 0: vr = 0
            elif vr > 255: vr = 255
            if vg < 0: vg = 0
            elif vg > 255: vg = 255
            if vb < 0: vb = 0
            elif vb > 255: vb = 255

            image[pos] = vr
            image[pos + 1] = vg
            image[pos + 2] = vb
            pos += 3
    return image

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption('Shaders')
    clock = pygame.time.Clock()

    t0 = time.perf_counter()
    raw = draw(shader_sphere, IMG_W, IMG_H)
    t1 = time.perf_counter()

    print(f"Render time: {(t1 - t0) * 1000:.2f} ms")

    surface = pygame.image.frombuffer(raw, (IMG_W, IMG_H), "RGB")
    surface = pygame.transform.scale(surface, (WIN_W, WIN_H))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.blit(surface, (0, 0))
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == '__main__':
    main()