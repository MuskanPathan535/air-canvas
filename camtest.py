import cv2

for i in range(6):
    cap = cv2.VideoCapture(i)
    print("Camera", i, ":", cap.isOpened())
    cap.release()
