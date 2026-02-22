import pygame
import time

from shader_graph import shader_sin
from shader_pacman import *
from shader_noise import *
from shader_value_noise import *


# Window settings
WIN_W, WIN_H = 512, 512     # window resolution
IMG_W, IMG_H = 256, 256     # render resolution
FPS = 60                    # target FPS

# Renderer
def draw(shader, width, height, t):
    # setting up coordinate grid (normalized)
    x = np.linspace(0.0, 1.0, width, endpoint=False)
    y = np.linspace(0.0, 1.0, height, endpoint=False)
    X, Y = np.meshgrid(x, y)

    # applying a shader
    r, g, b = shader(X, Y, t)

    # composing RGB image
    img = np.stack([r, g, b], axis=-1)

    # clamping values
    np.clip(img, 0.0, 1.0, out=img)

    # converting float [0, 1] to uint8 [0, 255]
    img = (img * 255).astype(np.uint8)

    return img

# Entry point
def main(shader):
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    clock = pygame.time.Clock()

    start_time = time.perf_counter()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # calculating time uniform
        t = time.perf_counter() - start_time

        # rendering a frame
        t0 = time.perf_counter()
        img = draw(shader, IMG_W, IMG_H, t)
        t1 = time.perf_counter()

        # calculating render time
        render_ms = (t1 - t0)*1000

        # converting numpy to pygame surface
        surface = pygame.surfarray.make_surface(np.transpose(img, (1, 0, 2)))

        # scale render to window res
        surface = pygame.transform.scale(surface, (WIN_W, WIN_H))

        # draw surface on screen
        screen.blit(surface, (0, 0))

        pygame.display.set_caption(
            f"render time: {render_ms:.2f} ms | FPS: {clock.get_fps():.1f}"
        )

        pygame.display.flip()   # update window
        clock.tick(FPS)         #limit FPS

    pygame.quit()


if __name__ == "__main__":
    main(shader_sin)