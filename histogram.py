import cv2
import matplotlib.pyplot as plt
import os


path_gambar = 'LOL-Dataset/high/1.png'

if not os.path.exists(path_gambar):
    print(f"Waduh bro, gambar tidak bisa ditemukan di path: {path_gambar}")
    print("isi folder high: ", os.listdir('LOL-Dataset/high'))
else:
    img = cv2.imread(path_gambar)

    img_rgb= cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    fig, ax = plt.subplots(1, 2, figsize=(12, 4))

    ax[0].imshow(img_rgb)
    ax[0].set_title('Citra Gambar Asli (gelap)')
    ax[0].axis('off')

    ax[1].hist(gray.ravel(), bins=256, range=[0, 256], color='black')
    ax[1].set_title('Histogram Grayscale')
    plt.tight_layout()

    # Simpan gambar hasil plot ke folder hasil_histogram
    plt.savefig('hasil_histogram/output_gelap.png', bbox_inches='tight')
    plt.show()
