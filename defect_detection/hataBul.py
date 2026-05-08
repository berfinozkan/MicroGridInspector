import cv2
import numpy as np

img = cv2.imread("foto3.jpeg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

H, W = gray.shape

grid_size = 10
cell_w = W // grid_size
cell_h = H // grid_size

sonuc = img.copy()

for i in range(grid_size):
    for j in range(grid_size):

        x1 = j * cell_w
        y1 = i * cell_h
        x2 = x1 + cell_w
        y2 = y1 + cell_h

        margin = 50

        cell = gray[
            y1 + margin:y2 - margin,
            x1 + margin:x2 - margin
        ]

        # adaptive threshold
        thresh = cv2.adaptiveThreshold(
            cell, 255,
            cv2.ADAPTIVE_THRESH_MEAN_C,
            cv2.THRESH_BINARY_INV,
            11, 2
        )

        kernel = np.ones((3,3), np.uint8)
        thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


        for c in contours:
            area = cv2.contourArea(c)

            if area < 20 or area > 1500:
                continue

            x, y, w, h = cv2.boundingRect(c)

            oran = w / float(h)

            # çizgi filtre
            if oran > 3 or oran < 0.3:
                continue

            doluluk = area / (w * h)

            if doluluk < 0.3:
                continue


            cv2.rectangle(sonuc, (x1, y1), (x2, y2), (0, 0, 255), 2)
            print(f"HATA -> satir:{i}, sutun:{j}")

            cv2.putText(sonuc, f"{i},{j}",
                        (x1 + 5, y1 + 20),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (200,255, 0), 2)

            break
sonuc = cv2.resize(sonuc, (600,600))
cv2.imshow("SONUC", sonuc)
cv2.waitKey(0)
cv2.destroyAllWindows()