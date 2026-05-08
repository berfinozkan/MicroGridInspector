import cv2
import numpy as np
import glob
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# gerekiyorsa yolu ver (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

GRID_X = 4
GRID_Y = 4

paths = sorted(glob.glob("cekilen_kareler/*.jpg"))
images = [cv2.imread(p) for p in paths]

h, w = images[0].shape[:2]

canvas = np.zeros((GRID_Y*h, GRID_X*w, 3), dtype=np.uint8)

def read_number(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # kontrast artır (çok önemli)
    gray = cv2.GaussianBlur(gray, (5,5), 0)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)

    text = pytesseract.image_to_string(
        thresh,
        config='--psm 6 -c tessedit_char_whitelist=0123456789'
    )

    # sadece sayı çek
    text = ''.join([c for c in text if c.isdigit()])

    if text == "":
        return None

    return int(text)

for img in images:

    num = read_number(img)

    if num is None:
        print("Okunamadı")
        continue

    print("Bulundu:", num)

    # GRID KONUM
    row = (num - 1) // GRID_X
    col = (num - 1) % GRID_X

    # sınır kontrol
    if row >= GRID_Y or col >= GRID_X:
        continue

    x = col * w
    y = row * h

    canvas[y:y+h, x:x+w] = img

cv2.imwrite("OCR_RESULT.jpg", canvas)
cv2.imshow("SONUC", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()