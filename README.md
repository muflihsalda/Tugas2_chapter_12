# Tugas2_chapter_12

## 1. Deteksi Tepi (1_deteksi_tepi.py)
Penjelasan Kode
cv2.imread('images/car4.jpg', cv2.IMREAD_GRAYSCALE): Memuat citra input langsung dalam format skala abu-abu (grayscale). Deteksi tepi hanya membutuhkan informasi intensitas kecerahan tiap piksel, bukan informasi warna (RGB).

cv2.Canny(image, 100, 200): Menerapkan fungsi Canny Edge Detection dengan dua nilai ambang batas (threshold). Nilai 100 adalah threshold minimum untuk memfilter tepi yang lemah, sedangkan 200 adalah threshold maksimum untuk mendeteksi tepi yang kuat.

# Analisis Hasil

<img width="995" height="533" alt="image" src="https://github.com/user-attachments/assets/0bf7255d-a55f-4190-81a6-6b8a5b1a20b3" />


Output menampilkan dua gambar secara berdampingan: citra asli dan citra biner hasil deteksi tepi.

Area yang mengalami perubahan kontras intensitas warna yang tajam (seperti siluet bodi mobil, batas roda, dan kaca) diubah menjadi garis putih solid, sementara area yang homogen diubah menjadi latar belakang hitam.

## 2. Ekstraksi Titik Kunci SIFT (2_titik_kunci_sift.py)
Penjelasan Kode
cv2.SIFT_create(): Menginisialisasi objek untuk algoritma SIFT (Scale-Invariant Feature Transform) guna mencari fitur lokal yang tidak terpengaruh oleh perubahan skala dan rotasi.

sift.detect(gray, None): Menganalisis gambar berskala abu-abu untuk mendeteksi lokasi koordinat titik-titik kunci (keypoints).

cv2.drawKeypoints(..., flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS): Menggambar fitur lingkaran pada lokasi keypoints yang terdeteksi. Parameter RICH_KEYPOINTS memastikan ukuran lingkaran dan arah panah yang digambar merepresentasikan skala serta orientasi fitur tersebut.

# Analisis Hasil

<img width="749" height="519" alt="image" src="https://github.com/user-attachments/assets/45d9a168-d58b-42f2-a6c6-6279e12ff0e5" />

Jendela visualisasi menampilkan gambar yang dipenuhi oleh lingkaran dengan warna dan ukuran bervariasi.

Lingkaran paling banyak terkonsentrasi pada area yang memiliki detail struktural tinggi, seperti sudut bangunan, tekstur jendela, atau bagian detail kendaraan. Ukuran lingkaran menunjukkan tingkatan skala di mana fitur tersebut dianggap unik.

## 3. Ekstraksi Fitur Tekstur LBP (3_tekstur_lbp.py)
Penjelasan Kode
feature.local_binary_pattern(image, P=8, R=1, method='uniform'): Mengonversi setiap piksel berdasarkan hubungan spasial dengan tetangganya. Parameter P=8 mengatur jumlah titik tetangga yang diperiksa, dan R=1 mengatur radius lingkaran pemeriksaan. Metode 'uniform' digunakan untuk menghasilkan representasi tekstur yang stabil terhadap rotasi.

Algoritma membandingkan nilai piksel pusat dengan 8 piksel di sekelilingnya, membentuk kode biner 8-bit, lalu mengubahnya kembali menjadi nilai desimal baru sebagai representasi kekuatan tekstur lokal.

# Analisis Hasil

<img width="854" height="326" alt="image" src="https://github.com/user-attachments/assets/28e8d439-14e3-43f8-bcf9-fa40eaf0aacc" />

Hasil visualisasi LBP memunculkan gambar dengan pola visual yang granular, menyerupai peta kontur mikro dari permukaan objek.

Area dengan tekstur seragam atau polos akan terlihat berwarna gelap atau datar. Sebaliknya, area dengan tekstur dinamis (seperti serat kayu atau guratan daun) akan menampilkan variasi nilai abu-abu yang padat, yang merepresentasikan karakteristik permukaan material.
