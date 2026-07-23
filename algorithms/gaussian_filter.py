import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    k_size = 5
    # Sigma=0 (Otomatik hesapla)
    blurred = cv2.GaussianBlur(img_bgr, (k_size, k_size), 0)
    
    code = f"""
# OpenCV Gauss Filtresi
blurred = cv2.GaussianBlur(img, ({k_size}, {k_size}), 0)
"""
    return blurred, code

def apply_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    k_size = 5
    # 1. 2D Gaussian Formülü ile Kernel Oluştur
    sigma = 0.3 * ((k_size - 1) * 0.5 - 1) + 0.8
    ax = np.linspace(-(k_size - 1) / 2., (k_size - 1) / 2., k_size)
    xx, yy = np.meshgrid(ax, ax)
    
    kernel = np.exp(-0.5 * (np.square(xx) + np.square(yy)) / np.square(sigma))
    kernel = kernel / np.sum(kernel) # Normalize et
    
    # 2. Uygula
    blurred = cv2.filter2D(img_bgr, -1, kernel)

    code = """
# Manuel Gauss Filtresi
# 2D Gaussian formülüyle kernel oluşturulup uygulanır.
# (Detaylı matematik formülü dosyada mevcuttur)

kernel = ... # Gaussian formülü
blurred = cv2.filter2D(img, -1, kernel)
"""
    return blurred, code