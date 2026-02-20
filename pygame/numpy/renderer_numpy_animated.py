import pygame
import time

from pygame.examples.grid import WINDOW_WIDTH

from shader_pacman import *


# Window settings
WIN_W, WIN_H = 512, 512     # window resolution
IMG_W, IMG_H = 256, 256     # render resolution
FPS = 60                    # target FPS

# Renderer
def draw(shader, width, height, t):
    # coordinate grid
    x = np.linspace(0.0, 1.0, width, endpoint=False)
    y = np.linspace(0.0, 1.0, height, endpoint=False)
    X, Y = np.meshgrid(x, y)

    # shader
    r, g, b = shader(X, Y, t)

    # stack → (H, W, 3)
    img = np.stack([r, g, b], axis=-1)

    # clamp
    np.clip(img, 0.0, 1.0, out=img)

    # float → uint8
    img = (img * 255).astype(np.uint8)

    return img

# Entry point
def main(shader):
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption("Animated CPU Shader (NumPy)")
    clock = pygame.time.Clock()

    start_time = time.perf_counter()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # time uniform
        t = time.perf_counter() - start_time

        # rendering a frame
        t0 = time.perf_counter()
        img = draw(shader, IMG_W, IMG_H, t)
        t1 = time.perf_counter()

        render_ms = (t1 - t0)*1000

        # numpy → pygame surface
        surface = pygame.surfarray.make_surface(np.transpose(img, (1, 0, 2)))
        surface = pygame.transform.scale(surface, (WIN_W, WIN_H))

        screen.blit(surface, (0, 0))

        pygame.display.set_caption(
            f"Animated CPU Shader | render: {render_ms:.2f} ms | FPS: {clock.get_fps():.1f}"
        )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main(pacman)