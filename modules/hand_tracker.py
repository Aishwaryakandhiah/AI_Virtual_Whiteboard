import cv2
import mediapipe as mp


class HandTracker:

    def __init__(
        self,
        mode=False,
        max_hands=1,
        detection_confidence=0.7,
        tracking_confidence=0.7,
    ):

        self.mode = mode
        self.max_hands = max_hands

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )

        self.drawer = mp.solutions.drawing_utils

        self.results = None

    def detect_hands(self, frame, draw=True):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(rgb)

        if self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                if draw:
                    self.drawer.draw_landmarks(
                        frame,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS,
                    )

        return frame

    def get_landmarks(self, frame):

        landmark_list = []
        hand_type = None

        if self.results and self.results.multi_hand_landmarks:

            hand = self.results.multi_hand_landmarks[0]

            h, w, _ = frame.shape

            for idx, landmark in enumerate(hand.landmark):

                x = int(landmark.x * w)
                y = int(landmark.y * h)

                landmark_list.append((idx, x, y))

            # Detect Left or Right hand
            if self.results.multi_handedness:

                hand_type = (
                    self.results.multi_handedness[0]
                    .classification[0]
                    .label
                )

        return landmark_list, hand_type