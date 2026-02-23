import time
import numpy as np
import dearpygui.dearpygui as dpg

from shaders.shader_graph import shader_sin
from shaders.shader_pacman import *
from shaders.shader_noise import *
from shaders.shader_value_noise import *
from shaders.shaders_sdf import *


# Window settings
WIN_W, WIN_H = 1366, 768            # window resolution
VIEWPORT_W, VIEWPORT_H = 512, 512   # viewport resolution
IMG_W, IMG_H = 256, 256             # render resolution
FPS = 60                            # target FPS


def upscale(img, scale_x, scale_y):
    """ Upscale image (nearest)
    :param img:
    :param scale_x:
    :param scale_y:
    :return:
    """
    return np.repeat(np.repeat(img, scale_x, axis=0), scale_y, axis=1)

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

def update_shader_viewport(shader, start_time, last_frame_time):
    now = time.perf_counter()
    frame_delta_time = now - last_frame_time

    # FPS limiter
    if frame_delta_time < (1.0 / FPS):
        return last_frame_time

    t = now - start_time

    # render
    t0 = time.perf_counter()
    img = draw(shader, IMG_W, IMG_H, t)

    # upscale
    scale_x = VIEWPORT_W // IMG_W
    scale_y = VIEWPORT_H // IMG_H
    img = upscale(img, scale_x, scale_y)

    texture_data = numpy_to_dpg_texture(img)

    t1 = time.perf_counter()
    render_ms = (t1 - t0) * 1000

    # updating GPU texture
    dpg.set_value("render_tex", texture_data)

    fps = 1.0 / frame_delta_time if frame_delta_time > 0.0 else 0.0
    fps_smooth = 60 * 0.9 + fps * 0.1

    dpg.set_value(
        item="render_info",
        value=f"Render time: {render_ms:.2f} ms | FPS: {fps_smooth:.2f}"
    )

    return now


def main(shader):
    dpg.create_context()

    # texture
    with dpg.texture_registry(show=False):
        # dpg.add_dynamic_texture(IMG_W, IMG_H, [0.0] * (IMG_W * IMG_H * 4), tag="render_tex")
        dpg.add_dynamic_texture(
            VIEWPORT_W,
            VIEWPORT_H,
            [0.0] * (VIEWPORT_W * VIEWPORT_H * 4),
            tag="render_tex"
        )

    # shader viewport
    with dpg.window(
            label="Shader Viewport",
            tag="shader_viewport",
            width=VIEWPORT_W+16,
            height=VIEWPORT_H+16+18+18+6,
            no_scrollbar=True,
            no_close=True,
            no_resize=True,
    ):
        dpg.add_text(
            default_value="render_info",
            tag="render_info",
        )
        dpg.add_image(
            "render_tex",
            width=VIEWPORT_W,
            height=VIEWPORT_H
        )

    with dpg.window(
        label="Shader Editor",
        tag="shader_editor",
        width=VIEWPORT_W,
        height=VIEWPORT_H,
    ):
        dpg.add_input_text(
            default_value="shader_source",
            tag="shader_source",
            multiline=True,
            width=-1,
            height=-1,
        )

    dpg.create_viewport(
        title="Py Shader Lab",
        width=WIN_W,
        height=WIN_H,
    )

    dpg.setup_dearpygui()
    dpg.show_viewport()

    start_time = time.perf_counter()
    last_frame_time = 0.0

    # главный цикл
    while dpg.is_dearpygui_running():
        last_frame_time = update_shader_viewport(shader, start_time, last_frame_time)
        dpg.render_dearpygui_frame()

    dpg.destroy_context()


if __name__ == "__main__":
    main(shader_sdf_sphere)
