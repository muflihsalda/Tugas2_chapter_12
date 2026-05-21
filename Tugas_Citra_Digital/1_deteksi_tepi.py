import cv2
import matplotlib.pyplot as plt

# Muat gambar dari folder 'images' dalam mode Grayscale (Skala Abu-abu)
# Pastikan file 'car4.jpg' sudah dimasukkan ke dalam folder 'images'
image = cv2.imread('images/car4.jpg', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Gambar 'images/car4.jpg' tidak ditemukan! Periksa folder Anda.")
    exit()

# Terapkan detektor tepi Canny (Threshold min: 100, max: 200)
edges = cv2.Canny(image, 100, 200)

# Tampilkan gambar asli dan tepinya secara berdampingan
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title('Original Image')
plt.imshow(image, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title('Canny Edges')
plt.imshow(edges, cmap='gray')
plt.axis('off')

plt.show()