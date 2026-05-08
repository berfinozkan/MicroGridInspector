import cv2
import numpy as np
import os
import glob

GRID_X = 4
GRID_Y = 4
TILE = 300
CROP_RATIO = 0.7
OVERLAP = 80

KAYIT_KLASOR = "cekilen_kareler"
os.makedirs(KAYIT_KLASOR, exist_ok=True)

kamera = cv2.VideoCapture(2)

sayac = 0

print("ENTER: çek | q: çık")

# ---------------- FOTO ÇEK ----------------
while True:
    ret, frame = kamera.read()
    if not ret:
        continue

    onizleme = frame.copy()

    cv2.putText(onizleme, f"{sayac+1}/{GRID_X*GRID_Y}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("kamera", onizleme)

    key = cv2.waitKey(1) & 0xFF

    if key == 13:

        dosya = os.path.join(KAYIT_KLASOR, f"img_{sayac:02d}.jpg")
        cv2.imwrite(dosya, frame)

        print(f"{sayac+1}. kare kaydedildi")

        sayac += 1

        if sayac >= GRID_X * GRID_Y:
            print("Çekim tamamlandı")
            break

    elif key == ord('q'):
        kamera.release()
        cv2.destroyAllWindows()
        exit()

kamera.release()
cv2.destroyAllWindows()

# ---------------- BİRLEŞTİR ----------------

def center_crop(img, ratio=0.7):
    h, w = img.shape[:2]
    ch, cw = int(h*ratio), int(w*ratio)
    y1 = (h-ch)//2
    x1 = (w-cw)//2
    return img[y1:y1+ch, x1:x1+cw]

paths = sorted(glob.glob("cekilen_kareler/*.jpg"))
images = [cv2.imread(p) for p in paths]

canvas = np.zeros((GRID_Y*TILE, GRID_X*TILE, 3), dtype=np.uint8)

prev_tile_gray = None

# 💣 SADECE GEREKEN KADAR KULLAN
max_img = min(len(images), GRID_X * GRID_Y)

for i in range(max_img):

    frame = images[i]

    tile = center_crop(frame, CROP_RATIO)
    tile = cv2.resize(tile, (TILE, TILE))

    tile_gray = cv2.cvtColor(tile, cv2.COLOR_BGR2GRAY)

    r = i // GRID_X

    if r % 2 == 0:
        c = i % GRID_X
    else:
        c = GRID_X - 1 - (i % GRID_X)

    # 💣 GÜVENLİK KONTROLÜ
    if r >= GRID_Y or c >= GRID_X:
        print("Grid dışı atlandı:", r, c)
        continue

    # 💣 KOMŞU HİZALAMA
    if prev_tile_gray is not None:

        # sağ-sol hizalama
        if c > 0:
            left_strip  = prev_tile_gray[:, -OVERLAP:]
            right_strip = tile_gray[:, :OVERLAP]

            shift, _ = cv2.phaseCorrelate(np.float32(left_strip), np.float32(right_strip))
            dx, dy = int(shift[0]), int(shift[1])

            M = np.float32([[1,0,0],[0,1,dy]])
            tile = cv2.warpAffine(tile, M, (TILE, TILE))

        # üst-alt hizalama
        if r > 0:
            top = canvas[(r-1)*TILE:r*TILE, c*TILE:(c+1)*TILE]

            # boş tile kontrolü
            if np.sum(top) > 0:
                top_gray = cv2.cvtColor(top, cv2.COLOR_BGR2GRAY)

                top_strip   = top_gray[-OVERLAP:, :]
                bottom_strip= tile_gray[:OVERLAP, :]

                shift, _ = cv2.phaseCorrelate(np.float32(top_strip), np.float32(bottom_strip))
                dx, dy = int(shift[0]), int(shift[1])

                M = np.float32([[1,0,dx],[0,1,0]])
                tile = cv2.warpAffine(tile, M, (TILE, TILE))

    # 💣 CANVAS SINIR KONTROLÜ
    if (r+1)*TILE <= canvas.shape[0] and (c+1)*TILE <= canvas.shape[1]:
        canvas[r*TILE:(r+1)*TILE, c*TILE:(c+1)*TILE] = tile
    else:
        print("Canvas dışı atlandı:", r, c)

    prev_tile_gray = cv2.cvtColor(tile, cv2.COLOR_BGR2GRAY)


# ---------------- SONUÇ ----------------

cv2.imshow("FINAL RESULT", canvas)
cv2.imwrite("FINAL_RESULT.jpg", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("BİRLEŞTİRME TAMAMLANDI")