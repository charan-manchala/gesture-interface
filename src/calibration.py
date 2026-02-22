import math

class Calibration:
    def __init__(self):
        self.hand_size = 100  # Default hand width in pixels
        self.pinch_threshold = 0.3  # Normalized (relative to hand size)
        self.debounce_threshold = 5

    def calibrate_hand_size(self, landmarks):
        if landmarks:
            # Calculate hand width (distance from pinky to thumb base)
            pinky_base = landmarks[0][17][1:]  # Landmark 17
            thumb_base = landmarks[0][1][1:]   # Landmark 1
            self.hand_size = self.get_distance(pinky_base, thumb_base)
            self.pinch_threshold = self.hand_size * 0.3  # 30% of hand size for pinch
        return self.hand_size

    def get_distance(self, p1, p2):
        return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

    def get_normalized_distance(self, p1, p2):
        return self.get_distance(p1, p2) / self.hand_size if self.hand_size > 0 else 0