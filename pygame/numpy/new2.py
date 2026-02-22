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
# IMG_W, IMG_H = 512, 512     # render resolution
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

# DearPyGui texture update
def update_texture(sender, app_data, user_data):
    shader = user_data["shader"]
    start_time = user_data["start_time"]

    # calculating time uniform
    t = time.perf_counter() - start_time

    # rendering a frame
    t0 = time.perf_counter()
    img = draw(shader, IMG_W, IMG_H, t)
    t1 = time.perf_counter()

    # calculating render time
    render_ms = (t1 - t0) * 1000

    # convert to float RGBA for DearPyGui
    # shape: (H, W, 3) -> (H*W*4)
    rgba = np.zeros((IMG_H, IMG_W, 4), dtype=np.float32)
    rgba[..., :3] = img / 255.0
    rgba[..., 3] = 1.0

    texture_data = rgba.flatten()

    dpg.set_value("render_tex", texture_data)
    dpg.set_item_label("shader_viewport", f"render time: {render_ms:.2f} ms")


def main(shader):
    dpg.create_context()


    # texture registry
    with dpg.texture_registry(show=False):
        # dynamic texture
        dpg.add_dynamic_texture(IMG_W, IMG_H, [0.0] * (IMG_W * IMG_H * 4), tag="render_tex")

    # main window
    with dpg.window(
            label="Shader Renderer",
            tag="shader_viewport",
            width=WIN_W,
            height=WIN_H,
            no_scrollbar=True,
    ):
        dpg.add_image("render_tex", width=WIN_W, height=WIN_H)

    dpg.create_viewport(title="Shader Renderer", width=WIN_W, height=WIN_H)
    dpg.setup_dearpygui()
    dpg.show_viewport()

    start_time = time.perf_counter()

    user_data = {
        "shader": shader,
        "start_time": start_time
    }

    # timer callback (frame loop)
    dpg.set_frame_callback(1, lambda s, a: update_texture(s, a, user_data))

    # main loop
    while dpg.is_dearpygui_running():
        update_texture(None, None, user_data)
        dpg.render_dearpygui_frame()
        # time.sleep(1.0 / FPS)

    dpg.destroy_context()


if __name__ == "__main__":
    main(shader_sin)
