import cv2
import numpy as np

ref = cv2.imread("referans_big.png")
refgray = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.resize(frame, (ref.shape[1], ref.shape[0]))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    diff = cv2.absdiff(refgray, gray)

    b, thresh = cv2.threshold(diff, 20, 255, cv2.THRESH_BINARY)

    contours, a = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for c in contours:
            x, y, w, h = cv2.boundingRect(c)
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,0,255), 2)

    cv2.imshow("Kamera", frame)
    cv2.imshow("Fark", thresh)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()