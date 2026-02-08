import cv2
from src.hand_detector import HandDetector
def main():
    cap = cv2.VideoCapture(0)
    detector = HandDetector()
    while True:
        success, frame = cap.read()
        if not success:
            print("Failed to access webcam")
            break
        landmarks, frame = detector.detect(frame)
        cv2.imshow("Gesture Interface - Day 1", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
if __name__ == "__main__":
    main()