import cv2

class HUD:
    def __init__(self):
        self.gesture = ""
        self.mode = ""
        self.fps = 0

    def update(self, gesture, mode, fps):
        self.gesture = gesture
        self.mode = mode
        self.fps = fps

    def draw(self, frame):
        cv2.putText(frame, f"Gesture: {self.gesture}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
        cv2.putText(frame, f"Mode: {self.mode}", (20, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,0), 2)
        cv2.putText(frame, f"FPS: {int(self.fps)}", (20, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,200,255), 2)
        return frame
