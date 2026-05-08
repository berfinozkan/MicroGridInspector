import cv2
import numpy as np
import os
import time

# ---------------- AYARLAR ----------------

GRID_X = 5
GRID_Y = 5

IMAGE_DIR = "captures"

os.makedirs(IMAGE_DIR, exist_ok=True)

kamera = cv2.VideoCapture(2)

if not kamera.isOpened():
    print("Kamera açılamadı")
    exit()

print("ENTER -> Fotoğraf çek")
print("Q -> Çık")

# ---------------- FOTO ÇEK ----------------

for y in range(GRID_Y):

    # snake scan
    sutunlar = range(GRID_X) if y % 2 == 0 else reversed(range(GRID_X))

    for x in sutunlar:

        cekildi = False

        while not cekildi:

            ret, frame = kamera.read()

            if not ret:
                continue

            # gerekiyorsa döndür
            frame = cv2.rotate(frame, cv2.ROTATE_180)

            onizleme = frame.copy()

            cv2.putText(
                onizleme,
                f"X:{x} Y:{y}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

            cv2.imshow("KAMERA", onizleme)

            key = cv2.waitKey(1) & 0xFF

            # ENTER
            if key == 13:

                dosya = os.path.join(IMAGE_DIR, f"{y}_{x}.jpg")

                cv2.imwrite(dosya, frame)

                print(f"Kaydedildi -> {dosya}")

                cekildi = True

                time.sleep(0.3)

            elif key == ord('q'):
                kamera.release()
                cv2.destroyAllWindows()
                exit()

kamera.release()
cv2.destroyAllWindows()

# ---------------- MOZAİK OLUŞTUR ----------------

print("\nMozaik oluşturuluyor...")

ilk = cv2.imread(os.path.join(IMAGE_DIR, "0_0.jpg"))

h, w = ilk.shape[:2]

canvas = np.zeros((GRID_Y*h, GRID_X*w, 3), dtype=np.uint8)

for y in range(GRID_Y):

    for x in range(GRID_X):

        path = os.path.join(IMAGE_DIR, f"{y}_{x}.jpg")

        img = cv2.imread(path)

        if img is None:
            print("Eksik görüntü:", path)
            continue

        canvas[
            y*h:(y+1)*h,
            x*w:(x+1)*w
        ] = img

# ---------------- SONUÇ ----------------

cv2.imwrite("FINAL_MOSAIC.jpg", canvas)

kucuk = cv2.resize(canvas, (900,900))

cv2.imshow("SONUC", kucuk)

print("\nMozaik kaydedildi -> FINAL_MOSAIC.jpg")

cv2.waitKey(0)
cv2.destroyAllWindows()