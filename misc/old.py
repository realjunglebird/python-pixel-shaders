def pacman_mouth(x, y):
    # if x > 0.5 and y < x and y > (-1 * x + 1):
    # if x > y > (-1 * x + 1):
    if (-0.75*x + 0.875) < y < 0.75*x + 0.125:
        return 0, 0, 0
    return 1, 1, 1

def pacman_mouth_debug(x, y):
    if (-0.5*x + 0.75) < y < 0.5*x + 0.25:
        return 0, 0, 1
    elif (-0.75*x + 0.875) < y < 0.75*x + 0.125:
        return 1, 1, 0
    elif (-1*x + 1) < y < x:
        return 0, 1, 0
    return 1, 1, 1