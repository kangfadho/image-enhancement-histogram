# Low-Light Image Enhancement & Histogram Analysis

Repository ini dibuat untuk memenuhi tugas mata kuliah **Pengolahan Citra**. Project ini berfokus pada analisis histogram citra gelap (*underexposed*) dan proses perbaikan kualitas citra (*image enhancement*) menggunakan Python dan OpenCV.

## 📌 Latar Belakang
Citra dengan pencahayaan rendah (low-light) memiliki distribusi intensitas piksel yang menumpuk di sisi kiri histogram (nilai rendah). Hal ini menyebabkan detail gambar tersembunyi dan kontras menjadi sangat rendah. Project ini mendemonstrasikan cara membaca histogram tersebut dan memperbaikinya.

## 🛠️ Tools & Library
- **Python 3.10**
- **OpenCV (`cv2`)** - Untuk pemrosesan citra dan manipulasi histogram.
- **Matplotlib** - Untuk visualisasi citra dan plot histogram.
- **NumPy** - Untuk komputasi array/matriks.

## 📂 Dataset
Project ini menggunakan sampel citra dari **LOL Dataset (Low-Light Dataset)**. Citra yang diuji merupakan gambar asli yang memiliki pencahayaan minim (diambil dari folder `low`).

## 🚀 Fitur & Metode
1. **Analisis Histogram:** Menampilkan distribusi intensitas piksel (grayscale & RGB) dari citra gelap.
2. **Histogram Equalization:** Pemerataan histogram secara global untuk merentangkan rentang dinamis citra.
3. **CLAHE (Contrast Limited Adaptive Histogram Equalization):** Metode perbaikan kontras lokal yang lebih baik untuk menghindari *noise* berlebih pada area gelap.

## 📊 Hasil (Before vs After)
*(Silakan taruh gambar hasil lu di folder `hasil_histogram/` lalu ganti link di bawah ini)*

| Sebelum (Gelap) | Sesudah (CLAHE) |
|:---:|:---:|
| ![Before](hasil_histogram/before.png) | ![After](hasil_histogram/after.png) |

## 💻 Cara Menjalankan Script
1. Clone repository ini:
   ```bash
   git clone https://github.com/username-lu/nama-repo-lu.git
