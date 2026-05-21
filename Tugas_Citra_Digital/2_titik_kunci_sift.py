import cv2
import matplotlib.pyplot as plt

# Muat gambar berwarna dari folder 'images'
# Gunakan gambar yang kaya sudut/fitur menonjol seperti arsitektur gedung
image = cv2.imread('images/gedung.jpg')

if image is None:
    print("Error: Gambar 'images/gedung.jpg' tidak ditemukan! Periksa folder Anda.")
    exit()

# Konversi ke skala abu-abu karena SIFT bekerja pada citra 1-channel
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Deteksi titik kunci SIFT
sift = cv2.SIFT_create()
keypoints = sift.detect(gray, None)

# Gambar poin kunci pada citra asli dengan lingkaran indikator ukuran fitur (RICH_KEYPOINTS)
image_with_keypoints = cv2.drawKeypoints(
    image, keypoints, None,
    flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
)

# Tampilkan gambar dengan poin kunci SIFT
plt.figure(figsize=(10, 6))
plt.title('SIFT Keypoints Extraction')
plt.imshow(cv2.cvtColor(image_with_keypoints, cv2.COLOR_BGR2RGB))
plt.axis('off')
plt.show()