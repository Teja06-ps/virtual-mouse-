from pynput.mouse import Controller
import pyautogui
import utils


class MouseController:

    def __init__(self, smoothening=5):

        # Mouse controller
        self.mouse = Controller()

        # Screen size
        self.screen_width, self.screen_height = pyautogui.size()

        # Previous coordinates
        self.prev_x = 0
        self.prev_y = 0

        # Smoothening factor
        self.smoothening = smoothening

        # Frame reduction
        self.frame_reduction = 20

    # =========================
    # MOVE MOUSE
    # =========================
    def move(self, x, y):

        """
        x and y are normalized
        mediapipe coordinates (0 to 1)
        """

        # Convert to screen coordinates
        screen_x = int(x * self.screen_width)
        screen_y = int(y * self.screen_height)

        # Smooth movement
        curr_x, curr_y = utils.smooth_coordinates(
            self.prev_x,
            self.prev_y,
            screen_x,
            screen_y,
            self.smoothening
        )

        # Limit inside screen
        curr_x = utils.clamp(
            curr_x,
            0,
            self.screen_width
        )

        curr_y = utils.clamp(
            curr_y,
            0,
            self.screen_height
        )

        # Move mouse
        self.mouse.position = (
            int(curr_x),
            int(curr_y)
        )

        # Save coordinates
        self.prev_x = curr_x
        self.prev_y = curr_y

    # =========================
    # LEFT CLICK
    # =========================
    def left_click(self):

        self.mouse.click(
            self.mouse.Button.left,
            1
        )

    # =========================
    # RIGHT CLICK
    # =========================
    def right_click(self):

        self.mouse.click(
            self.mouse.Button.right,
            1
        )

    # =========================
    # DOUBLE CLICK
    # =========================
    def double_click(self):

        pyautogui.doubleClick()

    # =========================
    # SCROLL
    # =========================
    def scroll(self, amount):

        self.mouse.scroll(
            0,
            amount
        )

    # =========================
    # DRAG
    # =========================
    def drag(self, x, y):

        self.mouse.press(
            self.mouse.Button.left
        )

        self.move(x, y)

    # =========================
    # RELEASE DRAG
    # =========================
    def release_drag(self):

        self.mouse.release(
            self.mouse.Button.left
        )
