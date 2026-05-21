from skimage import io, feature
import cv2  # Digunakan untuk validasi file saja
import matplotlib.pyplot as plt

# Validasi file terlebih dahulu sebelum dibaca oleh skimage
if cv2.imread('images/tekstur_kayu.jpg') is None:
    print("Error: Gambar 'images/tekstur_kayu.jpg' tidak ditemukan! Periksa folder Anda.")
    exit()

# Muat gambar dari folder 'images' langsung sebagai citra abu-abu
image = io.imread('images/tekstur_kayu.jpg', as_gray=True)

# Terapkan Pola Biner Lokal (LBP) 
# P=8 (tetangga piksel), R=1 (radius lingkaran)
lbp = feature.local_binary_pattern(image, P=8, R=1, method='uniform')

# Tampilkan gambar asli dan hasil ekstraksi tekstur LBP
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title('Original Texture Image')
plt.imshow(image, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title('Local Binary Pattern (LBP)')
plt.imshow(lbp, cmap='gray')
plt.axis('off')

plt.show()