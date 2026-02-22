import cv2
import time

from src.hand_detector import HandDetector
from src.gesture_recognizer import GestureRecognizer
from src.mouse_control import MouseControl
from src.system_control import SystemControl


def main():
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)

    detector = HandDetector()
    recognizer = GestureRecognizer()
    controller = MouseControl()
    system = SystemControl()

    prev_time = 0

    print("Gesture Interface Started (Press Q to Quit)")

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)

        landmarks, frame = detector.detect(frame)
        gesture = recognizer.recognize(landmarks)

        frame_h, frame_w, _ = frame.shape

        # Cursor (Index tip 8)
        if landmarks:
            x = landmarks[0][8][1]
            y = landmarks[0][8][2]
            controller.move_cursor(x, y, frame_w, frame_h)

        # Actions
        if gesture == "right_click":
            controller.right_click()

        elif gesture == "scroll_up":
            controller.scroll(60)

        elif gesture == "scroll_down":
            controller.scroll(-60)

        elif gesture == "volume_up":
            system.volume_up()

        elif gesture == "volume_down":
            system.volume_down()

        # FPS
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if curr_time != prev_time else 0
        prev_time = curr_time

        cv2.putText(frame, f"FPS: {int(fps)}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2)

        if gesture:
            cv2.putText(frame, f"{gesture}",
                        (20, 80),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 0, 0),
                        2)

        cv2.imshow("Gesture Interface", frame)

        if cv2.waitKey(16) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
