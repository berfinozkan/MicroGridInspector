import cv2
import os

KAYIT_KLASOR = "cekilen_kareler"
os.makedirs(KAYIT_KLASOR, exist_ok=True)

kamera = cv2.VideoCapture(2)

if not kamera.isOpened():
    print("Kamera açılamadı")
    exit()

print("ENTER: çek | q: çık")

sayac = 0
TOPLAM = 25

while sayac < TOPLAM:

    ret, frame = kamera.read()
    if not ret:
        continue

    cv2.putText(frame, f"{sayac+1}/{TOPLAM}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("kamera", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == 13:  # ENTER
        dosya = os.path.join(KAYIT_KLASOR, f"img_{sayac:02d}.jpg")
        cv2.imwrite(dosya, frame)
        print("Kaydedildi:", dosya)
        sayac += 1

    elif key == ord('q'):
        break

kamera.release()
cv2.destroyAllWindows()