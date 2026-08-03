import cv2
import time


class FPSCounter:

    def __init__(self):
        self.previous_time = time.time()

    def draw(self, frame):

        current_time = time.time()

        fps = 1 / (current_time - self.previous_time)

        self.previous_time = current_time

        cv2.putText(
            frame,
            f"FPS : {int(fps)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        return frame