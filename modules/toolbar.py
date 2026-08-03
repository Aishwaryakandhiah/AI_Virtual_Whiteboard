import cv2

from config import *


class Toolbar:

    def __init__(self):

        self.current_color = PURPLE_BRUSH
        self.current_tool = "Brush"

    def draw_toolbar(self, frame):

        cv2.rectangle(frame, (0, 0), (1280, TOOLBAR_HEIGHT), (50, 50, 50), -1)

        # Purple
        cv2.rectangle(frame, (20, 15), (70, 55), PURPLE_BRUSH, -1)

        # Blue
        cv2.rectangle(frame, (100, 15), (150, 55), BLUE_BRUSH, -1)

        # Green
        cv2.rectangle(frame, (180, 15), (230, 55), GREEN_BRUSH, -1)

        # Red
        cv2.rectangle(frame, (260, 15), (310, 55), RED_BRUSH, -1)

        # Eraser
        cv2.rectangle(frame, (340, 15), (430, 55), WHITE, -1)
        cv2.putText(
            frame,
            "Erase",
            (350, 42),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            BLACK,
            2,
        )

        # Clear
        cv2.rectangle(frame, (460, 15), (560, 55), WHITE, -1)
        cv2.putText(
            frame,
            "Clear",
            (475, 42),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            BLACK,
            2,
        )

        return frame

    def select_tool(self, x, canvas):

        if 20 <= x <= 70:
            self.current_color = PURPLE_BRUSH
            self.current_tool = "Brush"

        elif 100 <= x <= 150:
            self.current_color = BLUE_BRUSH
            self.current_tool = "Brush"

        elif 180 <= x <= 230:
            self.current_color = GREEN_BRUSH
            self.current_tool = "Brush"

        elif 260 <= x <= 310:
            self.current_color = RED_BRUSH
            self.current_tool = "Brush"

        elif 340 <= x <= 430:
            self.current_color = ERASER_COLOR
            self.current_tool = "Eraser"

        elif 460 <= x <= 560:
            canvas.clear()

        return self.current_color, self.current_tool