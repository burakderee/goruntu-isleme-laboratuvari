import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # OpenCV'de 'filter2D' ile özel bir keskinleştirme kerneli kullanmak standarttır.
    kernel = np.array([[0, -1, 0], 
                       [-1, 5, -1], 
                       [0, -1, 0]])
    
    sharpened = cv2.filter2D(img_bgr, -1, kernel)
    
    code = """
# OpenCV Keskinleştirme (Filter2D)
# Merkez değeri pozitif ve yüksek, komşular negatif.
kernel = [[0, -1, 0], [-1, 5, -1], [0, -1, 0]]
res = cv2.filter2D(img, -1, kernel)
"""
    return sharpened, code

def apply_manual(img_bgr):
    """
    Matematiksel Yöntem: Orijinal Resim + c * (Orijinal - Smoothed)
    Veya doğrudan Laplacian ekleme: Image - Laplacian
    """
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # 1. Laplacian Kenarları Bul
    kernel_lap = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], dtype=np.float32)
    laplacian = cv2.filter2D(img_bgr, cv2.CV_64F, kernel_lap)
    
    # 2. Orijinal resimden Laplacian'ı ÇIKAR (Formül: I - Laplacian)
    # Not: Kernel merkezimiz negatif (-4) olduğu için çıkarıyoruz.
    img_float = img_bgr.astype(np.float32)
    sharpened = img_float - laplacian
    
    # 3. Kırpma (0-255 arasına sabitle)
    sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)

    code = """
# Manuel Keskinleştirme (Gradient Method)
# Formül: Keskin = Orijinal - Laplacian

laplacian = filter2D(img, kernel_lap)
result = img - laplacian
result = np.clip(result, 0, 255)
"""
    return sharpened, code