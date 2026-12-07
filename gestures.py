import cv2
import time
import random
import pyautogui

from pynput.mouse import Button, Controller

import utils


mouse = Controller()

# =========================
# CLICK COOLDOWN
# =========================
last_click_time = 0
click_delay = 0.8


# =========================
# FIND INDEX FINGER TIP
# =========================
def find_index_tip(hand_landmarks, mp_hands):

    if hand_landmarks is None:
        return None

    index_tip = hand_landmarks.landmark[
        mp_hands.HandLandmark.INDEX_FINGER_TIP
    ]

    return index_tip


# =========================
# DRAW HAND LANDMARKS
# =========================
def draw_landmarks(frame, hand_landmarks, draw, mp_hands):

    draw.draw_landmarks(
        frame,
        hand_landmarks,
        mp_hands.HAND_CONNECTIONS
    )


# =========================
# CONVERT LANDMARKS
# =========================
def get_landmark_list(hand_landmarks):

    landmark_list = []

    for lm in hand_landmarks.landmark:
        landmark_list.append((lm.x, lm.y))

    return landmark_list


# =========================
# GESTURE ACTIONS
# =========================
def perform_gesture(
        gesture,
        frame,
        mouse_controller,
        x=None,
        y=None
):

    global last_click_time

    current_time = time.time()

    # -------------------------
    # MOVE
    # -------------------------
    if gesture == "MOVE":

        if x is not None and y is not None:
            mouse_controller.move(x, y)

        cv2.putText(
            frame,
            "MOVE",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    # -------------------------
    # LEFT CLICK
    # -------------------------
    elif gesture == "LEFT_CLICK":

        if current_time - last_click_time > click_delay:

            mouse.click(Button.left, 1)

            last_click_time = current_time

        cv2.putText(
            frame,
            "LEFT CLICK",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

    # -------------------------
    # RIGHT CLICK
    # -------------------------
    elif gesture == "RIGHT_CLICK":

        if current_time - last_click_time > click_delay:

            mouse.click(Button.right, 1)

            last_click_time = current_time

        cv2.putText(
            frame,
            "RIGHT CLICK",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    # -------------------------
    # DOUBLE CLICK
    # -------------------------
    elif gesture == "DOUBLE_CLICK":

        if current_time - last_click_time > click_delay:

            pyautogui.doubleClick()

            last_click_time = current_time

        cv2.putText(
            frame,
            "DOUBLE CLICK",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

    # -------------------------
    # SCREENSHOT
    # -------------------------
    elif gesture == "SCREENSHOT":

        if current_time - last_click_time > click_delay:

            screenshot = pyautogui.screenshot()

            label = random.randint(1000, 9999)

            screenshot.save(
                f"screenshot_{label}.png"
            )

            last_click_time = current_time

        cv2.putText(
            frame,
            "SCREENSHOT",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 0),
            2
        )

    # -------------------------
    # CLOSE WINDOW
    # -------------------------
    elif gesture == "CLOSE":

        if current_time - last_click_time > click_delay:

            pyautogui.hotkey('alt', 'f4')

            last_click_time = current_time

        cv2.putText(
            frame,
            "CLOSE WINDOW",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )


# =========================
# MAIN GESTURE DETECTOR
# =========================
def detect_and_execute_gesture(
        frame,
        hand_landmarks,
        draw,
        mp_hands,
        mouse_controller
):

    # Draw landmarks
    draw_landmarks(
        frame,
        hand_landmarks,
        draw,
        mp_hands
    )

    # Landmark list
    landmark_list = get_landmark_list(
        hand_landmarks
    )

    # Detect fingers
    fingers = utils.fingers_up(
        landmark_list
    )

    # Debugging
    print(fingers)

    # Detect gesture
    gesture = utils.detect_gesture(
        fingers
    )

    # Index finger tip
    index_tip = find_index_tip(
        hand_landmarks,
        mp_hands
    )

    # Mouse movement
    x = None
    y = None

    if index_tip is not None:

        x = index_tip.x
        y = index_tip.y

    # Perform action
    perform_gesture(
        gesture,
        frame,
        mouse_controller,
        x,
        y
    )

    return gesture
