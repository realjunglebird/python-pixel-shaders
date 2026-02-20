import pygame
import numpy as np
import time


# ====== НАСТРОЙКИ ======
WIN_W, WIN_H = 512, 512     # окно
IMG_W, IMG_H = 256, 256     # внутренний рендер
FPS = 60


# ====== SHADER (ВЕКТОРИЗОВАННЫЙ) ======
def shader(x, y):
    # x, y — numpy-массивы формы (H, W)

    r = x
    g = y
    b = 0.3 + 0.3 * np.sin(10 * x)

    return r, g, b


# ====== РЕНДЕР ======
def draw_np(shader, width, height):
    # координатная сетка
    x = np.linspace(0.0, 1.0, width, endpoint=False)
    y = np.linspace(0.0, 1.0, height, endpoint=False)
    X, Y = np.meshgrid(x, y)

    # shader
    r, g, b = shader(X, Y)

    # stack → (H, W, 3)
    img = np.stack([r, g, b], axis=-1)

    # clamp
    np.clip(img, 0.0, 1.0, out=img)

    # float → uint8
    img = (img * 255).astype(np.uint8)

    return img


# ====== MAIN ======
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption("CPU Shader NumPy")
    clock = pygame.time.Clock()

    # ====== РЕНДЕР ======
    t0 = time.perf_counter()
    img = draw_np(shader, IMG_W, IMG_H)
    t1 = time.perf_counter()

    print(f"NumPy render time: {(t1 - t0)*1000:.2f} ms")

    # numpy → pygame surface
    surface = pygame.surfarray.make_surface(np.transpose(img, (1, 0, 2)))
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


if __name__ == "__main__":
    main()