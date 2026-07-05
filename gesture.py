import cv2
import mediapipe as mp

mpHands = mp.solutions.hands

class GestureDetector:

    def __init__(self):
        self.hands = mpHands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.drawer = mp.solutions.drawing_utils

    def peace(self, image):

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        result = self.hands.process(rgb)

        if not result.multi_hand_landmarks:
            return False

        hand = result.multi_hand_landmarks[0]

        self.drawer.draw_landmarks(
            image,
            hand,
            mpHands.HAND_CONNECTIONS
        )

        lm = hand.landmark

        index = lm[8].y < lm[6].y
        middle = lm[12].y < lm[10].y
        ring = lm[16].y > lm[14].y
        pinky = lm[20].y > lm[18].y

        peace = index and middle and ring and pinky

        if peace:
            cv2.putText(
                image,
                "PEACE",
                (20,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

        return peace

    def fist(self, image):

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        result = self.hands.process(rgb)

        if not result.multi_hand_landmarks:
            return False

        hand = result.multi_hand_landmarks[0]

        self.drawer.draw_landmarks(
            image,
            hand,
            mpHands.HAND_CONNECTIONS
        )

        lm = hand.landmark

        thumb = lm[4].x < lm[3].x
        index = lm[8].y > lm[6].y
        middle = lm[12].y > lm[10].y
        ring = lm[16].y > lm[14].y
        pinky = lm[20].y > lm[18].y

        return index and middle and ring and pinky