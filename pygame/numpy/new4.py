import time
import numpy as np
import dearpygui.dearpygui as dpg

from shader_graph import shader_sin
from shader_pacman import *
from shader_noise import *
from shader_value_noise import *

# Window settings
WIN_W, WIN_H = 1366, 768            # window resolution
VIEWPORT_W, VIEWPORT_H = 512, 512   # viewport resolution
IMG_W, IMG_H = 256, 256             # render resolution
FPS = 60                            # target FPS

# Renderer (без изменений)
def draw(shader, width, height, t):
    x = np.linspace(0.0, 1.0, width, endpoint=False)
    y = np.linspace(0.0, 1.0, height, endpoint=False)
    X, Y = np.meshgrid(x, y)
    r, g, b = shader(X, Y, t)
    img = np.stack([r, g, b], axis=-1)
    np.clip(img, 0.0, 1.0, out=img)
    img = (img * 255).astype(np.uint8)
    return img

def main(shader):
    dpg.create_context()

    # текстура
    with dpg.texture_registry(show=False):
        dpg.add_dynamic_texture(IMG_W, IMG_H, [0.0] * (IMG_W * IMG_H * 4), tag="render_tex")

    # окно
    with dpg.window(
            label="Shader Renderer",
            tag="main_window",
            width=VIEWPORT_W+16,
            height=VIEWPORT_H+16,
            no_scrollbar=True,
            no_close=True,
            no_title_bar=True,
    ):
        dpg.add_image(
            "render_tex",
            width=VIEWPORT_W,
            height=VIEWPORT_H
        )

    # dpg.show_style_editor()

    dpg.create_viewport(
        title="Shader Renderer",
        width=WIN_W,
        height=WIN_H,
    )
    dpg.setup_dearpygui()
    dpg.show_viewport()

    start_time = time.perf_counter()
    last_frame_time = 0.0

    # главный цикл
    while dpg.is_dearpygui_running():
        now = time.perf_counter()
        if now - last_frame_time < 1.0 / FPS:
            dpg.render_dearpygui_frame()
            continue

        last_frame_time = now
        t = now - start_time

        t0 = time.perf_counter()
        img = draw(shader, IMG_W, IMG_H, t)
        t1 = time.perf_counter()
        render_ms = (t1 - t0) * 1000

        # подготовка данных текстуры
        rgba = np.zeros((IMG_H, IMG_W, 4), dtype=np.float32)
        rgba[..., :3] = img / 255.0
        rgba[..., 3] = 1.0
        texture_data = rgba.flatten()

        dpg.set_value("render_tex", texture_data)
        dpg.set_item_label("main_window", f"render time: {render_ms:.2f} ms")

        dpg.render_dearpygui_frame()

    dpg.destroy_context()

if __name__ == "__main__":
    main(shader_sin)