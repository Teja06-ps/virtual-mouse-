import numpy as np
import math
import time


# =========================
# ANGLE CALCULATION
# =========================
def get_angle(a, b, c):
    """
    Calculate angle between 3 points.
    """

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(
        c[1] - b[1],
        c[0] - b[0]
    ) - np.arctan2(
        a[1] - b[1],
        a[0] - b[0]
    )

    angle = np.abs(np.degrees(radians))

    if angle > 180:
        angle = 360 - angle

    return angle


# =========================
# DISTANCE CALCULATION
# =========================
def get_distance(points):
    """
    Calculate distance between two points.
    """

    if len(points) < 2:
        return 0

    (x1, y1), (x2, y2) = points[0], points[1]

    distance = math.hypot(x2 - x1, y2 - y1)

    return distance


# =========================
# NORMALIZED DISTANCE
# =========================
def get_normalized_distance(points, scale=1000):
    """
    Convert normalized mediapipe distance
    into scaled value.
    """

    distance = get_distance(points)

    return np.interp(distance, [0, 1], [0, scale])


# =========================
# MOUSE SMOOTHING
# =========================
def smooth_coordinates(prev_x, prev_y, x, y, smoothening=5):
    """
    Smooth mouse movement.
    """

    curr_x = prev_x + (x - prev_x) / smoothening
    curr_y = prev_y + (y - prev_y) / smoothening

    return curr_x, curr_y


# =========================
# FPS CALCULATION
# =========================
class FPS:
    def __init__(self):
        self.prev_time = 0
        self.curr_time = 0

    def get_fps(self):

        self.curr_time = time.time()

        fps = 0

        if self.curr_time != self.prev_time:
            fps = 1 / (self.curr_time - self.prev_time)

        self.prev_time = self.curr_time

        return int(fps)


# =========================
# FINGER STATE DETECTION
# =========================
def fingers_up(landmark_list):
    """
    Detect which fingers are up.

    Returns:
    [thumb, index, middle, ring, pinky]
    1 = up
    0 = down
    """

    fingers = []

    if len(landmark_list) < 21:
        return [0, 0, 0, 0, 0]

    # Thumb
    if landmark_list[4][0] > landmark_list[3][0]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    tip_ids = [8, 12, 16, 20]

    for tip in tip_ids:

        if landmark_list[tip][1] < landmark_list[tip - 2][1]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


# =========================
# GESTURE DETECTION
# =========================
def detect_gesture(fingers):

    # MOVE
    if fingers == [0, 1, 1, 0, 0]:
        return "MOVE"

    # LEFT CLICK
    elif fingers == [0, 1, 0, 0, 0]:
        return "LEFT_CLICK"

    # RIGHT CLICK
    elif fingers == [0, 0, 1, 0, 0]:
        return "RIGHT_CLICK"

    # DOUBLE CLICK
    elif fingers == [0, 1, 1, 1, 1]:
        return "DOUBLE_CLICK"

    # SCREENSHOT
    elif fingers == [1, 1, 1, 1, 1]:
        return "SCREENSHOT"

    # CLOSE WINDOW
    elif fingers == [0, 0, 0, 0, 0]:
        return "CLOSE"

    else:
        return "NONE"


# =========================
# BOUNDARY LIMITER
# =========================
def clamp(value, min_value, max_value):
    """
    Restrict value inside range.
    """

    return max(min_value, min(value, max_value))
