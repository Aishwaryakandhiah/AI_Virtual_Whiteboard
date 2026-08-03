import cv2
import numpy as np
import os
from datetime import datetime


class DrawingCanvas:

    MAX_HISTORY = 50

    def __init__(self, width, height):

        self.width = width
        self.height = height

        # Main canvas
        self.canvas = np.zeros(
            (height, width, 3),
            dtype=np.uint8
        )

        # Undo / Redo
        self.undo_stack = []
        self.redo_stack = []

        # Previous coordinates
        self.previous_x = None
        self.previous_y = None

        # Stroke tracking
        self.is_drawing = False
        self.current_stroke = []
        self.stroke_finished = False

        # Brush settings
        self.color = (255, 0, 255)
        self.thickness = 8

        # Save blank canvas
        self.save_state()

    # ==================================================
    # Brush Settings
    # ==================================================

    def set_brush(self, color, thickness):
        self.color = color
        self.thickness = thickness

    def change_color(self, color):
        self.color = color

    def change_thickness(self, thickness):
        self.thickness = thickness

    # ==================================================
    # Free Drawing
    # ==================================================

    def draw(self, x, y):

        if self.previous_x is None:

            self.previous_x = x
            self.previous_y = y

            self.current_stroke = [(x, y)]

            self.is_drawing = True
            return

        cv2.line(
            self.canvas,
            (self.previous_x, self.previous_y),
            (x, y),
            self.color,
            self.thickness
        )

        self.current_stroke.append((x, y))

        self.previous_x = x
        self.previous_y = y

        self.is_drawing = True

    def end_stroke(self):

        if self.is_drawing:

            self.save_state()

            self.stroke_finished = True

            self.is_drawing = False

        self.previous_x = None
        self.previous_y = None

    def get_current_stroke(self):
        return self.current_stroke.copy()

    def clear_current_stroke(self):
        self.current_stroke.clear()
        self.stroke_finished = False

    def reset(self):
        self.previous_x = None
        self.previous_y = None

    # ==================================================
    # Shape Rendering
    # ==================================================

    def remove_last_stroke(self):
   

     if len(self.undo_stack) > 0:
        self.canvas = self.undo_stack[-1].copy()

    def draw_perfect_line(self, start, end):

        cv2.line(
            self.canvas,
            tuple(start),
            tuple(end),
            self.color,
            self.thickness
        )

        self.save_state()

    def draw_perfect_rectangle(self, start, end):

        cv2.rectangle(
            self.canvas,
            tuple(start),
            tuple(end),
            self.color,
            self.thickness
        )

        self.save_state()

    def draw_perfect_circle(self, center, radius):

        cv2.circle(
            self.canvas,
            tuple(center),
            int(radius),
            self.color,
            self.thickness
        )

        self.save_state()

    def draw_shape(self, shape, data):

        if shape == "line":

            self.draw_perfect_line(
                data["start"],
                data["end"]
            )

        elif shape == "rectangle":

            self.draw_perfect_rectangle(
                data["start"],
                data["end"]
            )

        elif shape == "circle":

            self.draw_perfect_circle(
                data["center"],
                data["radius"]
            )

    # ==================================================
    # Undo / Redo
    # ==================================================

    def save_state(self):

        self.undo_stack.append(
            self.canvas.copy()
        )

        if len(self.undo_stack) > self.MAX_HISTORY:
            self.undo_stack.pop(0)

        self.redo_stack.clear()

    def undo(self):

        if len(self.undo_stack) > 1:

            current = self.undo_stack.pop()

            self.redo_stack.append(current)

            self.canvas = self.undo_stack[-1].copy()

    def redo(self):

        if self.redo_stack:

            state = self.redo_stack.pop()

            self.undo_stack.append(state.copy())

            self.canvas = state.copy()

    def undo_available(self):
        return len(self.undo_stack) > 1

    def redo_available(self):
        return len(self.redo_stack) > 0

    # ==================================================
    # Canvas Operations
    # ==================================================

    def clear(self):

        self.canvas[:] = 0

        self.save_state()

    def get_canvas(self):
        return self.canvas.copy()

    def is_empty(self):
        return not np.any(self.canvas)

    def clear_history(self):

        self.undo_stack.clear()
        self.redo_stack.clear()

        self.canvas[:] = 0

        self.save_state()

    # ==================================================
    # Save Image
    # ==================================================

    def save(self):

        os.makedirs(
            "outputs",
            exist_ok=True
        )

        filename = datetime.now().strftime(
            "outputs/drawing_%Y%m%d_%H%M%S.png"
        )

        cv2.imwrite(
            filename,
            self.canvas
        )

        return filename

    # ==================================================
    # Merge Camera + Canvas
    # ==================================================

    def merge(self, frame):

        gray = cv2.cvtColor(
            self.canvas,
            cv2.COLOR_BGR2GRAY
        )

        _, mask = cv2.threshold(
            gray,
            20,
            255,
            cv2.THRESH_BINARY
        )

        mask_inv = cv2.bitwise_not(mask)

        frame_bg = cv2.bitwise_and(
            frame,
            frame,
            mask=mask_inv
        )

        drawing_fg = cv2.bitwise_and(
            self.canvas,
            self.canvas,
            mask=mask
        )

        return cv2.add(
            frame_bg,
            drawing_fg
        )