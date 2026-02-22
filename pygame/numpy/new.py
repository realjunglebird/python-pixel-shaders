import time
import numpy as np
import dearpygui.dearpygui as dpg

from shader_graph import shader_sin
from shader_pacman import *
from shader_noise import *
from shader_value_noise import *

# Window / render settings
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

# Convert numpy image to DearPyGui texture format (float RGBA)
def numpy_to_dpg_texture(img):
    # img: uint8 RGB
    h, w, _ = img.shape

    # normalize to 0..1 and add alpha channel
    rgba = np.zeros((h, w, 4), dtype=np.float32)
    rgba[..., :3] = img.astype(np.float32) / 255.0
    rgba[..., 3] = 1.0  # alpha

    return rgba.flatten()


def main(shader):
    dpg.create_context()

    dpg.create_viewport(title="Shader Renderer (DearPyGui)", width=WIN_W, height=WIN_H)

    with dpg.texture_registry(show=False):
        texture_data = np.zeros((IMG_H * IMG_W * 4,), dtype=np.float32)
        texture_id = dpg.add_dynamic_texture(width=IMG_W, height=IMG_H, default_value=texture_data)

    with dpg.window(label="Renderer", width=WIN_W, height=WIN_H):
        image_id = dpg.add_image(texture_id, width=IMG_W, height=IMG_H)

    dpg.setup_dearpygui()
    dpg.show_viewport()

    start_time = time.perf_counter()
    last_time = 0

    while dpg.is_dearpygui_running():
        now = time.perf_counter()
        if now - last_time < 1.0 / FPS:
            dpg.render_dearpygui_frame()
            continue

        last_time = now

        # calculating time uniform
        t = now - start_time

        # rendering a frame
        t0 = time.perf_counter()
        img = draw(shader, IMG_W, IMG_H, t)
        t1 = time.perf_counter()

        render_ms = (t1 - t0) * 1000

        # update texture
        tex = numpy_to_dpg_texture(img)
        dpg.set_value(texture_id, tex)

        # update window title
        dpg.set_viewport_title(f"render time: {render_ms:.2f} ms | FPS: {1.0/(now-last_time+1e-6):.1f}")

        dpg.render_dearpygui_frame()

    dpg.destroy_context()


if __name__ == "__main__":
    main(shader_pacman_animated)
