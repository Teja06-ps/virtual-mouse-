import cv2
import mediapipe as mp

import utils
import gestures

from mouse_control import MouseController


# =========================
# MEDIAPIPE SETUP
# =========================
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    model_complexity=0,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)


# =========================
# MOUSE CONTROLLER
# =========================
mouse_controller = MouseController(
    smoothening=5
)


# =========================
# FPS COUNTER
# =========================
fps_counter = utils.FPS()


# =========================
# CAMERA SETUP
# =========================
cap = cv2.VideoCapture(0)

# Lower resolution = faster FPS
cap.set(3, 640)
cap.set(4, 480)


# =========================
# MAIN LOOP
# =========================
def main():

    while True:

        success, frame = cap.read()

        if not success:
            break

        # Flip frame
        frame = cv2.flip(frame, 1)

        # Convert BGR -> RGB
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Process hand tracking
        results = hands.process(
            rgb_frame
        )

        # =========================
        # HAND DETECTION
        # =========================
        if results.multi_hand_landmarks:

            for hand_landmarks in results.multi_hand_landmarks:

                gestures.detect_and_execute_gesture(
                    frame,
                    hand_landmarks,
                    mp_draw,
                    mp_hands,
                    mouse_controller
                )

        # =========================
        # FPS DISPLAY
        # =========================
        fps = fps_counter.get_fps()

        cv2.putText(
            frame,
            f"FPS: {fps}",
            (20, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # =========================
        # SHOW WINDOW
        # =========================
        cv2.imshow(
            "Jarvis Hand Control",
            frame
        )

        # =========================
        # EXIT
        # =========================
        key = cv2.waitKey(1)

        if key == ord('q'):
            break

    # =========================
    # CLEANUP
    # =========================
    cap.release()

    cv2.destroyAllWindows()


# =========================
# START PROGRAM
# =========================
if __name__ == "__main__":
    main()
