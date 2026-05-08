import cv2
import numpy as np

img_size = 800
grid_size = 10
cell = img_size // grid_size

# beyaz arka plan
img = np.ones((img_size, img_size, 3), dtype=np.uint8) * 255

font = cv2.FONT_HERSHEY_SIMPLEX
num = 1

for i in range(grid_size):
    for j in range(grid_size):

        x1 = j * cell
        y1 = i * cell
        x2 = x1 + cell
        y2 = y1 + cell

        # 🔥 ÇİFT GRID (senin eski stil)
        cv2.line(img, (x1, y1), (x2, y1), (0,0,0), 2)
        cv2.line(img, (x1, y1+3), (x2, y1+3), (0,0,0), 1)

        cv2.line(img, (x1, y1), (x1, y2), (0,0,0), 2)
        cv2.line(img, (x1+3, y1), (x1+3, y2), (0,0,0), 1)

        # son satır ve sütun için kapatma
        if i == grid_size-1:
            cv2.line(img, (x1, y2), (x2, y2), (0,0,0), 2)
            cv2.line(img, (x1, y2-3), (x2, y2-3), (0,0,0), 1)

        if j == grid_size-1:
            cv2.line(img, (x2, y1), (x2, y2), (0,0,0), 2)
            cv2.line(img, (x2-3, y1), (x2-3, y2), (0,0,0), 1)

        # 🔥 YEŞİL NUMARA
        cv2.putText(img, str(num),
                    (x1 + 8, y1 + 30),
                    font, 0.7,
                    (0,255,0), 2)

        num += 1

cv2.imwrite("final_referans.png", img)

cv2.imshow("referans", img)
cv2.waitKey(0)
cv2.destroyAllWindows()