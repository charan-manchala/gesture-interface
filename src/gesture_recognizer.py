import math
import time

class GestureRecognizer:
    def __init__(self):
        self.last_gesture = None
        self.gesture_start_time = 0
        self.confirm_delay = 0.3  # 300ms hold

    def distance(self, p1, p2):
        return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

    def recognize(self, landmarks):
        if not landmarks:
            return None

        lm = landmarks[0]

        thumb = lm[4][1:]
        index = lm[8][1:]
        middle = lm[12][1:]
        ring = lm[16][1:]
        pinky = lm[20][1:]

        gesture = None

        # Right click (4 & 8 touch)
        if self.distance(thumb, index) < 30:
            gesture = "right_click"

        # Scroll up
        elif index[1] < lm[6][2] and middle[1] < lm[10][2]:
            gesture = "scroll_up"

        # Scroll down
        elif index[1] > lm[6][2] and middle[1] > lm[10][2]:
            gesture = "scroll_down"

        # Volume up (4 fingers up)
        elif (index[1] < lm[6][2] and
              middle[1] < lm[10][2] and
              ring[1] < lm[14][2] and
              pinky[1] < lm[18][2]):
            gesture = "volume_up"

        # Volume down
        elif (index[1] > lm[6][2] and
              middle[1] > lm[10][2] and
              ring[1] > lm[14][2] and
              pinky[1] > lm[18][2]):
            gesture = "volume_down"

        # Confirmation logic
        now = time.time()

        if gesture == self.last_gesture:
            if now - self.gesture_start_time > self.confirm_delay:
                return gesture
        else:
            self.last_gesture = gesture
            self.gesture_start_time = now

        return None
