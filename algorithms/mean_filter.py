import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    k_size = 5
    blurred = cv2.blur(img_bgr, (k_size, k_size))
    
    code = f"""
# OpenCV Ortalama (Mean) Filtresi
# {k_size}x{k_size} boyutunda kutu ortalaması.
blurred = cv2.blur(img, ({k_size}, {k_size}))
"""
    return blurred, code

def apply_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    k_size = 5
    # Kernel: Hepsi 1/25 olan 5x5 matris
    kernel = np.ones((k_size, k_size), np.float32) / (k_size * k_size)
    
    blurred = cv2.filter2D(img_bgr, -1, kernel)

    code = f"""
# Manuel Ortalama Filtresi
# 5x5'lik, her elemanı 1/25 olan matrisle konvolüsyon.
kernel = np.ones(({k_size}, {k_size}), np.float32) / ({k_size}**2)
blurred = cv2.filter2D(img, -1, kernel)
"""
    return blurred, code