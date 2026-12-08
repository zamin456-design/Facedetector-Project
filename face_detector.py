import cv2
import mediapipe
face_classifier = cv2.CascadeClassifier(
    r"C:/Users/Dell/Desktop/Facedetector Project/haarcascade_frontalface_default.xml"
)
capture = cv2.VideoCapture(0)

if not capture.isOpened():
    raise RuntimeError("Could not open the camera")

try:
    while True:
        success, image = capture.read()
        if not success:
            break

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_classifier.detectMultiScale(gray, 1.1, 5)
        for x, y, width, height in faces:
            cv2.rectangle(image, (x, y), (x + width, y + height), (0, 255, 0), 4)

        cv2.imshow("Face Detector", image)
        if cv2.waitKey(1) == 27:
            break
finally:
    capture.release()
    cv2.destroyAllWindows()