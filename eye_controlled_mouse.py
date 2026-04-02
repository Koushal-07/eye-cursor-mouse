import cv2
import mediapipe
import pyautogui
cam = cv2.VideoCapture(0)
while True:
    _, image = cam.read()
    cv2.imshow("Eye controlled mouse",image)
    key = cv2.waitkey(100)
    if key ==27:
        break
cam.release()
cv2.destoryAllWindow()