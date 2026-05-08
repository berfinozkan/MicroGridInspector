import cv2
import numpy as np

GRID_X = 3
GRID_Y = 3
OVERLAP = 120

kamera = cv2.VideoCapture(2)

rows = []
current_row = None
sayac = 0


def stitch_horizontal(img1, img2):
    h = img1.shape[0]

    left = img1[:, -OVERLAP:]
    right = img2[:, :OVERLAP]

    shift, _ = cv2.phaseCorrelate(
        np.float32(cv2.cvtColor(left, cv2.COLOR_BGR2GRAY)),
        np.float32(cv2.cvtColor(right, cv2.COLOR_BGR2GRAY))
    )

    dx = int(shift[0])

    M = np.float32([[1, 0, dx], [0, 1, 0]])
    aligned = cv2.warpAffine(img2, M, (img2.shape[1], h))

    diff = cv2.absdiff(left, aligned[:, :OVERLAP])
    score = np.sum(diff, axis=2)
    cut = np.argmin(np.sum(score, axis=0))

    # 🔥 BLENDING EKLENDİ
    result = np.zeros((h, img1.shape[1] + img2.shape[1] - OVERLAP, 3), dtype=np.uint8)

    result[:, :img1.shape[1]] = img1

    start = img1.shape[1] - OVERLAP + cut
    blend_width = 30

    for i in range(blend_width):
        alpha = i / blend_width

        if start + i < result.shape[1] and i < aligned.shape[1]:
            result[:, start + i] = (
                (1 - alpha) * result[:, start + i] +
                alpha * aligned[:, i]
            )

    remaining_width = result.shape[1] - (start + blend_width)
    aligned_part = aligned[:, blend_width:blend_width + remaining_width]

    result[:, start + blend_width:] = aligned_part

    return result


def stitch_vertical(img1, img2):
    w = img1.shape[1]

    top = img1[-OVERLAP:, :]
    bottom = img2[:OVERLAP, :]

    shift, _ = cv2.phaseCorrelate(
        np.float32(cv2.cvtColor(top, cv2.COLOR_BGR2GRAY)),
        np.float32(cv2.cvtColor(bottom, cv2.COLOR_BGR2GRAY))
    )

    dy = int(shift[1])

    M = np.float32([[1, 0, 0], [0, 1, dy]])
    aligned = cv2.warpAffine(img2, M, (w, img2.shape[0]))

    result = np.zeros((img1.shape[0] + img2.shape[0] - OVERLAP, w, 3), dtype=np.uint8)
    result[:img1.shape[0], :] = img1
    result[img1.shape[0]-OVERLAP:, :] = aligned

    return result


print("ENTER: çek")

while True:
    ret, frame = kamera.read()
    if not ret:
        continue

    cv2.imshow("kamera", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == 13:
        sayac += 1
        img = cv2.resize(frame, (600, 600))

        print(f"{sayac}. kare")

        if sayac % GRID_X == 1:
            print(f"\n--- {len(rows) + 1}. SATIR BAŞLADI ---")

        if current_row is None:
            current_row = img
        else:
            current_row = stitch_horizontal(current_row, img)

        if sayac % GRID_X == 0:
            print("Satır tamamlandı")
            rows.append(current_row)
            current_row = None

        if sayac == GRID_X * GRID_Y:
            print("\nTarama işlemi tamamlandı.")
            break

    elif key == ord('q'):
        print("\nTarama kullanıcı tarafından durduruldu.")
        break


kamera.release()
cv2.destroyAllWindows()


# son satır
if current_row is not None:
    rows.append(current_row)


# final birleştirme
print("Final birleştiriliyor...")

final = rows[0]

for i in range(1, len(rows)):
    final = stitch_vertical(final, rows[i])

cv2.imshow("FINAL", final)
cv2.imwrite("FINAL_RESULT2.jpg", final)

cv2.waitKey(0)
cv2.destroyAllWindows()