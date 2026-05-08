import cv2
import numpy as np
img1 = cv2.imread("referans_big.png")
img2 = cv2.imread("foto.jpeg")
img1 = cv2.resize(img1, (img2.shape[1], img2.shape[0])) #aynı boyuta getırmemız lazım

fark=cv2.absdiff(img1,img2)

gray=cv2.cvtColor(fark,cv2.COLOR_BGR2GRAY)

a,thresh=cv2.threshold(gray,30,255,cv2.THRESH_BINARY)

contours,b=cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

for i in contours:
    x,y,w,h=cv2.boundingRect(i)
    cv2.rectangle(img2,(x,y),(x+w,y+h),(0,0,255),1)
fark=cv2.resize(fark,(600,600))
img1=cv2.resize(img1,(600,600))
img2=cv2.resize(img2,(600,600))
cv2.imshow("referans gorsel",img1)
cv2.imshow("cekilen gorsel",img2)
cv2.imshow("fark",thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()

