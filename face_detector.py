from pathlib import Path

import cv2

CASCADE_PATH = Path(__file__).resolve().with_name("haarcascade_frontalface_default.xml")


def main() -> None:
    face_classifier = cv2.CascadeClassifier(str(CASCADE_PATH))
    if face_classifier.empty():
        raise FileNotFoundError(f"Could not load face cascade: {CASCADE_PATH}")

    capture = cv2.VideoCapture(0)
    if not capture.isOpened():
        capture.release()
        raise RuntimeError("Could not open the camera")

    try:
        while True:
            success, image = capture.read()
            if not success:
                raise RuntimeError("Could not read a frame from the camera")

            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray, 1.1, 5)
            for x, y, width, height in faces:
                cv2.rectangle(
                    image,
                    (x, y),
                    (x + width, y + height),
                    (0, 255, 0),
                    4,
                )

            cv2.imshow("Face Detector", image)
            if cv2.waitKey(1) & 0xFF in (27, ord("q")):
                break
    finally:
        capture.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
