import pygame
import time
import math


# ====== НАСТРОЙКИ ======
WIN_W, WIN_H = 600, 600     # окно
IMG_W, IMG_H = 200, 200     # внутренний рендер (меньше = быстрее)
FPS = 60


# ====== SHADER ======
def shader(x, y, t):
    """
    x, y ∈ [0,1)
    t = time (seconds)
    """

    # центрированные координаты
    cx = x - 0.5
    cy = y - 0.5

    r = math.sqrt(cx*cx + cy*cy)
    a = math.atan2(cy, cx)

    # анимация
    waves = math.sin(10*r - t*3.0)
    rot = math.sin(a*3 + t)

    red   = 0.5 + 0.5 * waves
    green = 0.5 + 0.5 * math.sin(a*4 + t)
    blue  = 0.5 + 0.5 * rot

    return red, green, blue


# ====== РЕНДЕР ======
def draw(shader, width, height, t):
    image = bytearray(width * height * 3)

    w_inv = 1.0 / width
    h_inv = 1.0 / height

    sh = shader
    pos = 0

    for y in range(height):
        fy = y * h_inv
        for x in range(width):
            fx = x * w_inv

            r, g, b = sh(fx, fy, t)

            vr = int(r * 255)
            vg = int(g * 255)
            vb = int(b * 255)

            if vr < 0: vr = 0
            elif vr > 255: vr = 255
            if vg < 0: vg = 0
            elif vg > 255: vg = 255
            if vb < 0: vb = 0
            elif vb > 255: vb = 255

            image[pos]     = vr
            image[pos + 1] = vg
            image[pos + 2] = vb
            pos += 3

    return image


# ====== MAIN ======
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption("Animated CPU Shader")
    clock = pygame.time.Clock()

    start_time = time.perf_counter()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # ===== time uniform =====
        t = time.perf_counter() - start_time

        # ===== render =====
        t0 = time.perf_counter()
        raw = draw(shader, IMG_W, IMG_H, t)
        t1 = time.perf_counter()

        surface = pygame.image.frombuffer(raw, (IMG_W, IMG_H), "RGB")
        surface = pygame.transform.scale(surface, (WIN_W, WIN_H))

        screen.blit(surface, (0, 0))
        pygame.display.flip()

        # FPS + профилинг
        render_ms = (t1 - t0) * 1000
        pygame.display.set_caption(
            f"Animated CPU Shader | render: {render_ms:.2f} ms | FPS: {clock.get_fps():.1f}"
        )

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()