import numpy as np


# ===== PACMAN BODY =====
def pacman_body(x, y):
    x_center = 0.5
    y_center = 0.5
    radius = 0.4

    dist = np.sqrt((x - x_center)**2 + (y - y_center)**2)

    mask = dist <= radius   # boolean mask
    body = np.zeros(x.shape + (3,), dtype=np.float32)

    body[..., 0] = mask * 1.0  # R
    body[..., 1] = mask * 1.0  # G
    body[..., 2] = mask * 0.0  # B

    return body

# ===== PACMAN EYE =====
def pacman_eye(x, y):
    x_center = 0.65
    y_center = 0.25
    radius = 0.07

    dist = np.sqrt((x - x_center)**2 + (y - y_center)**2)
    mask = dist <= radius

    eye = np.ones(x.shape + (3,), dtype=np.float32)
    eye[..., 0] = np.where(mask, 0.0, 1.0)
    eye[..., 1] = np.where(mask, 0.0, 1.0)
    eye[..., 2] = np.where(mask, 0.0, 1.0)

    return eye


# ===== PACMAN MOUTH =====
def pacman_mouth(x, y, k):
    cx, cy = 0.5, 0.5

    b_top = cy - k * cx
    y_top = k * x + b_top

    b_bottom = cy + k * cx
    y_bottom = -k * x + b_bottom

    mouth_open = (y > y_bottom) & (y < y_top)

    mouth = np.ones(x.shape + (3,), dtype=np.float32)
    mouth[..., 0] = np.where(mouth_open, 0.0, 1.0)
    mouth[..., 1] = np.where(mouth_open, 0.0, 1.0)
    mouth[..., 2] = np.where(mouth_open, 0.0, 1.0)

    return mouth


# ===== COMPOSE SHADER =====
def shader_pacman(x, y, k):
    body  = pacman_body(x, y)
    eye   = pacman_eye(x, y)
    mouth = pacman_mouth(x, y, k)

    # покомпонентное умножение как в твоём оригинале
    rgb = body * eye * mouth
    return rgb[..., 0], rgb[..., 1], rgb[..., 2]


# ===== ANIMATED SHADER =====
def pacman(x, y, t):
    k = 0.5 + 0.5 * np.sin(t * 5.0)
    return shader_pacman(x, y, k)