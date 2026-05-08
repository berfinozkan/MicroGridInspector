import cv2
import numpy as np
import os
import time

# --- 1. AYARLAR ---
# Klasörler
IMAGE_DIR = "cekilen_kareler"
OUTPUT_DIR = "birlestirilmis_sonuc"
if not os.path.exists(IMAGE_DIR): os.makedirs(IMAGE_DIR)
if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)

kamera = cv2.VideoCapture(2)  # Kamera bağlantısı
if not kamera.isOpened():
    print("Hata: Kamera açılamadı!")
    exit()

# Kameranın çözünürlüğünü al (Birleştirme için önemli)
# Mevcut satırlar:
KARE_W = int(kamera.get(cv2.CAP_PROP_FRAME_WIDTH))
KARE_H = int(kamera.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Döndürme yapacağımız için bu iki değeri yer değiştirtelim:
KARE_W, KARE_H = KARE_H, KARE_W

# Tarama alanı (Kamera çözünürlüğüne göre ayarla)
GRID_X = 3  # Yan yana kaç fotoğraf çekilecek
GRID_Y = 3  # Alt alta kaç fotoğraf çekilecek

# Boş bir tuval oluştur (Tüm çekilen kareleri birleştirmek için)
# Bu tuval, tüm alanın toplam boyutunda olacak
final_mozaik = np.zeros((GRID_Y * KARE_H, GRID_X * KARE_W, 3), np.uint8)

# --- 2. MANUEL TARAMA VE ÇEKİM DÖNGÜSÜ ---
print("--- MANUEL TARAMA BAŞLADI ---")
print("Her konumda ENTER'a basarak fotoğraf çekin. Çıkmak için 'q'ya basın.")

try:
    for y in range(GRID_Y):
        # Yılan Tarama mantığı
        sutunlar = range(GRID_X) if y % 2 == 0 else reversed(range(GRID_X))

        for x in sutunlar:
            foto_cekildi_mi = False
            while not foto_cekildi_mi:
                ret, kare = kamera.read()
                kare = cv2.rotate(kare, cv2.ROTATE_90_CLOCKWISE)

                if not ret:
                    print("Hata: Görüntü alınamıyor!")
                    time.sleep(1)
                    continue

                # Canlı önizleme üzerine bilgi yaz
                goruntu_onizleme = kare.copy()
                cv2.putText(goruntu_onizleme, f"KONUM: X={x}, Y={y}", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(goruntu_onizleme, "ENTER: Cek | Q: Cikis", (10, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                cv2.imshow("Mikroskop Onizleme", goruntu_onizleme)

                key = cv2.waitKey(1) & 0xFF
                if key == 13:  # ENTER tuşu
                    dosya_adi = os.path.join(IMAGE_DIR, f"kare_x{x:02d}_y{y:02d}.jpg")
                    cv2.imwrite(dosya_adi, kare)
                    print(f"-> Kaydedildi: {dosya_adi}")

                    # Çekilen kareyi anında final mozaiğe yerleştir
                    final_mozaik[y * KARE_H:(y + 1) * KARE_H, x * KARE_W:(x + 1) * KARE_W] = kare

                    foto_cekildi_mi = True
                    time.sleep(0.5)  # Çekim sonrası kısa bir bekleme
                elif key == ord('q'):  # 'q' tuşu
                    print("Tarama kullanıcı tarafından iptal edildi.")
                    exit()

    print("\n--- Tarama ve Tüm Kareler Başarıyla Çekildi! ---")
finally:
    kamera.release()
    cv2.destroyAllWindows()

# 1. Fotoğrafların olduğu klasörü oku
image_path = "cekilen_kareler"
image_files = [os.path.join(image_path, f) for f in os.listdir(image_path) if f.endswith('.jpg')]

images = []
for file in image_files:
    img = cv2.imread(file)
    if img is not None:
        images.append(img)

# 2. Stitcher (Dikişleyici) nesnesini oluştur
# Mode 0: Panorama (Geniş açılı manzara gibi)
# Mode 1: Scans (Senin projen gibi düzlem taramalar için)
stitcher = cv2.Stitcher_create(cv2.Stitcher_SCANS)

print("Görseller dikişleniyor (Stitching), bu işlem biraz vakit alabilir...")

# 3. Birleştirme işlemini başlat
status, stitched_img = stitcher.stitch(images)

if status == cv2.Stitcher_OK:
    cv2.imwrite("gercek_stitching_sonuc.jpg", stitched_img)
    cv2.imshow("Stitching Sonucu", stitched_img)
    print("Stitching başarıyla tamamlandı!")
    cv2.waitKey(0)
else:
    print(f"Hata: Stitching başarısız oldu. Hata kodu: {status}")
    # Hata kodu 1 ise resimler arasında yeterli ortak nokta bulamamış demektir.

