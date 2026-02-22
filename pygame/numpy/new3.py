import time
import numpy as np
import dearpygui.dearpygui as dpg

from shader_graph import shader_sin
from shader_pacman import *
from shader_noise import *
from shader_value_noise import *

# Window settings
WIN_W, WIN_H = 512, 512     # window resolution
IMG_W, IMG_H = 256, 256     # render resolution
FPS = 60                   # target FPS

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

# Global state
start_time = None
texture_tag = "render_texture"
last_frame_time = 0.0


def update_frame():
    global last_frame_time

    now = time.perf_counter()
    if now - last_frame_time < 1.0 / FPS:
        return
    last_frame_time = now

    # calculating time uniform
    t = now - start_time

    # rendering a frame
    t0 = time.perf_counter()
    img = draw(shader_sin, IMG_W, IMG_H, t)
    t1 = time.perf_counter()

    render_ms = (t1 - t0) * 1000

    # DearPyGui expects normalized float RGBA [0..1]
    img_f = img.astype(np.float32) / 255.0
    alpha = np.ones((IMG_H, IMG_W, 1), dtype=np.float32)
    img_rgba = np.concatenate([img_f, alpha], axis=-1)

    # flatten
    img_flat = img_rgba.flatten().tolist()

    # update texture
    dpg.set_value(texture_tag, img_flat)

    # update window title
    dpg.set_viewport_title(f"render time: {render_ms:.2f} ms | FPS: {1.0 / (now - last_frame_time + 1e-6):.1f}")


# Entry point
def main():
    global start_time

    dpg.create_context()

    with dpg.texture_registry(show=False):
        # empty texture init
        empty = np.zeros((IMG_H, IMG_W, 4), dtype=np.float32).flatten().tolist()
        dpg.add_dynamic_texture(IMG_W, IMG_H, empty, tag=texture_tag)

    with dpg.window(label="Shader Renderer", width=WIN_W, height=WIN_H, no_scrollbar=True, no_title_bar=True):
        dpg.add_image(texture_tag, width=WIN_W, height=WIN_H)

    dpg.create_viewport(title='Shader Renderer', width=WIN_W, height=WIN_H)
    dpg.setup_dearpygui()
    dpg.show_viewport()

    start_time = time.perf_counter()

    # main loop
    while dpg.is_dearpygui_running():
        update_frame()
        dpg.render_dearpygui_frame()

    dpg.destroy_context()


if __name__ == "__main__":
    main()
