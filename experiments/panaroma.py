import cv2
import os
import glob
import numpy as np

# ---------------- AYAR ----------------
KAYIT_KLASOR = "cekilen_kareler"
os.makedirs(KAYIT_KLASOR, exist_ok=True)

GRID_X = 4
GRID_Y = 4

kamera = cv2.VideoCapture(2)

if not kamera.isOpened():
    print("Kamera açılamadı")
    exit()

print("ENTER: çek | q: çık")

sayac = 0

# ---------------- FOTO ÇEK ----------------
for y in range(GRID_Y):

    sutunlar = range(GRID_X) if y % 2 == 0 else reversed(range(GRID_X))

    for x in sutunlar:

        cekildi = False

        while not cekildi:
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
                print("Kaydedildi:", dosya)

                sayac += 1
                cekildi = True

            elif key == ord('q'):
                kamera.release()
                cv2.destroyAllWindows()
                exit()

kamera.release()
cv2.destroyAllWindows()

# ---------------- STITCHING ----------------

print("Birleştiriliyor...")

paths = sorted(glob.glob("cekilen_kareler/*.jpg"))
images = [cv2.imread(p) for p in paths]

h, w = images[0].shape[:2]

# ---------- SHIFT ----------
def shift_right(img1, img2):
    overlap = int(w * 0.3)
    g1 = cv2.cvtColor(img1[:, w-overlap:], cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(img2[:, :overlap], cv2.COLOR_BGR2GRAY)
    (dx, dy), _ = cv2.phaseCorrelate(np.float32(g1), np.float32(g2))
    return int(dx), int(dy)

def shift_down(img1, img2):
    overlap = int(h * 0.3)
    g1 = cv2.cvtColor(img1[h-overlap:, :], cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(img2[:overlap, :], cv2.COLOR_BGR2GRAY)
    (dx, dy), _ = cv2.phaseCorrelate(np.float32(g1), np.float32(g2))
    return int(dx), int(dy)

# ---------- GRID INDEX ----------
def idx(r, c):
    if r % 2 == 0:
        return r * GRID_X + c
    else:
        return r * GRID_X + (GRID_X - 1 - c)

# ---------- GLOBAL SİSTEM ----------
N = GRID_X * GRID_Y

Ax, bx = [], []
Ay, by = [], []

for r in range(GRID_Y):
    for c in range(GRID_X):
        i = idx(r, c)

        if c < GRID_X - 1:
            j = idx(r, c+1)
            dx, dy = shift_right(images[i], images[j])

            row = [0]*N
            row[j] = 1
            row[i] = -1
            Ax.append(row); bx.append(dx)

            row = [0]*N
            row[j] = 1
            row[i] = -1
            Ay.append(row); by.append(dy)

        if r < GRID_Y - 1:
            j = idx(r+1, c)
            dx, dy = shift_down(images[i], images[j])

            row = [0]*N
            row[j] = 1
            row[i] = -1
            Ax.append(row); bx.append(dx)

            row = [0]*N
            row[j] = 1
            row[i] = -1
            Ay.append(row); by.append(dy)

# referans sabitle
row = [0]*N; row[0]=1
Ax.append(row); bx.append(0)
Ay.append(row); by.append(0)

Ax, bx = np.array(Ax), np.array(bx)
Ay, by = np.array(Ay), np.array(by)

solx, *_ = np.linalg.lstsq(Ax, bx, rcond=None)
soly, *_ = np.linalg.lstsq(Ay, by, rcond=None)

# ---------- POZİSYON ----------
positions = {}
for r in range(GRID_Y):
    for c in range(GRID_X):
        i = idx(r, c)
        positions[(r,c)] = (int(solx[i]), int(soly[i]))

# normalize
minx = min(p[0] for p in positions.values())
miny = min(p[1] for p in positions.values())

for k in positions:
    x,y = positions[k]
    positions[k] = (x-minx, y-miny)

# canvas
maxx = max(p[0] for p in positions.values()) + w
maxy = max(p[1] for p in positions.values()) + h

canvas = np.zeros((maxy, maxx, 3), dtype=np.uint8)

for r in range(GRID_Y):
    for c in range(GRID_X):
        i = idx(r,c)
        x,y = positions[(r,c)]
        canvas[y:y+h, x:x+w] = images[i]

cv2.imwrite("FINAL_RESULT.jpg", canvas)
cv2.imshow("SONUC", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()