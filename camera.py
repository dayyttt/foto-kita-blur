import cv2

class Camera:

    def __init__(self):
        # Pakai DirectShow di Windows
        self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        if not self.cap.isOpened():
            raise Exception("Camera tidak dapat dibuka!")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    def read(self):
        return self.cap.read()

    def release(self):
        self.cap.release()