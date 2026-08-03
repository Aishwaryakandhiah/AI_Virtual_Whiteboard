import cv2
import numpy as np
import math


class ShapeDetector:

    def detect(self, points):
        """
        Detects a shape from hand-drawn points.

        Returns:
            "line"
            "rectangle"
            "circle"
            None
        """

        if len(points) < 15:
            return None

        pts = np.array(points, dtype=np.float32)

        # ---------------------------------
        # LINE DETECTION
        # ---------------------------------

        vx, vy, x0, y0 = cv2.fitLine(
            pts,
            cv2.DIST_L2,
            0,
            0.01,
            0.01
        )

        errors = []

        for px, py in pts:

            distance = abs(
                float(vy) * (px - float(x0))
                -
                float(vx) * (py - float(y0))
            )

            errors.append(distance)

        line_error = np.mean(errors)

        print("Line error:", round(line_error, 2))

        if line_error < 20:
            return "line"

        # ---------------------------------
        # CLOSED CONTOUR
        # ---------------------------------

        contour = pts.astype(np.int32).reshape((-1, 1, 2))

        perimeter = cv2.arcLength(
            contour,
            True
        )

        area = abs(
            cv2.contourArea(contour)
        )

        if perimeter == 0:
            return None

        # ---------------------------------
        # RECTANGLE DETECTION
        # ---------------------------------

        approx = cv2.approxPolyDP(
            contour,
            0.04 * perimeter,
            True
        )

        vertices = len(approx)

        if vertices == 4:

            x, y, w, h = cv2.boundingRect(approx)

            ratio = w / float(h)

            if (
                0.4 <= ratio <= 2.5
                and
                w > 30
                and
                h > 30
            ):
                return "rectangle"

        # ---------------------------------
        # CIRCLE DETECTION
        # ---------------------------------

        circularity = (
            4 * math.pi * area
        ) / (perimeter * perimeter)

        print("Circularity:", round(circularity, 2))

        if circularity > 0.55:
            return "circle"

        return None

    # =====================================
    # SHAPE PARAMETERS
    # =====================================

    def get_shape_data(self, points, shape):

        pts = np.array(
            points,
            dtype=np.int32
        )

        # -------------------------------
        # LINE
        # -------------------------------

        if shape == "line":

            return {

                "start": (
                    int(pts[0][0]),
                    int(pts[0][1])
                ),

                "end": (
                    int(pts[-1][0]),
                    int(pts[-1][1])
                )

            }

        # -------------------------------
        # RECTANGLE
        # -------------------------------

        elif shape == "rectangle":

            x, y, w, h = cv2.boundingRect(pts)

            return {

                "start": (
                    int(x),
                    int(y)
                ),

                "end": (
                    int(x + w),
                    int(y + h)
                )

            }

        # -------------------------------
        # CIRCLE
        # -------------------------------

        elif shape == "circle":

            (cx, cy), radius = cv2.minEnclosingCircle(pts)

            return {

                "center": (
                    int(cx),
                    int(cy)
                ),

                "radius": int(radius)

            }

        return None