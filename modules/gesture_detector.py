class GestureDetector:

    def __init__(self):
        pass

    def fingers_up(self, landmarks, hand_type):

        if len(landmarks) == 0:
            return []

        fingers = []

        # -----------------------------
        # Thumb Detection
        # -----------------------------
        if hand_type == "Right":
            fingers.append(1 if landmarks[4][1] > landmarks[3][1] else 0)
        else:
            fingers.append(1 if landmarks[4][1] < landmarks[3][1] else 0)

        # -----------------------------
        # Index Finger
        # -----------------------------
        fingers.append(1 if landmarks[8][2] < landmarks[6][2] else 0)

        # -----------------------------
        # Middle Finger
        # -----------------------------
        fingers.append(1 if landmarks[12][2] < landmarks[10][2] else 0)

        # -----------------------------
        # Ring Finger
        # -----------------------------
        fingers.append(1 if landmarks[16][2] < landmarks[14][2] else 0)

        # -----------------------------
        # Pinky Finger
        # -----------------------------
        fingers.append(1 if landmarks[20][2] < landmarks[18][2] else 0)

        return fingers

    # ----------------------------------
    # Draw Mode
    # ----------------------------------
    def is_draw_mode(self, fingers):

        if len(fingers) != 5:
            return False

        # Ignore thumb
        return (
            fingers[1] == 1 and
            fingers[2] == 0 and
            fingers[3] == 0 and
            fingers[4] == 0
        )

    # ----------------------------------
    # Selection Mode
    # ----------------------------------
    def is_selection_mode(self, fingers):

        if len(fingers) != 5:
            return False

        return (
            fingers[1] == 1 and
            fingers[2] == 1
        )

    # ----------------------------------
    # Fist
    # ----------------------------------
    def is_fist(self, fingers):

        if len(fingers) != 5:
            return False

        return sum(fingers) == 0

    # ----------------------------------
    # Open Palm
    # ----------------------------------
    def is_open_palm(self, fingers):

        if len(fingers) != 5:
            return False

        return (
            fingers[1] == 1 and
            fingers[2] == 1 and
            fingers[3] == 1 and
            fingers[4] == 1
        )