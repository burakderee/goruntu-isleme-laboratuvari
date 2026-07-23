import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # Kernel: 5x5'lik bir kutu
    kernel = np.ones((5,5), np.uint8)
    
    # OpenCV Erosion
    erosion = cv2.erode(img_bgr, kernel, iterations=1)
    
    code = """
# OpenCV Erosion (Aşındırma)
# Kernel içindeki en küçük piksel değerini alır (Min Filter).
kernel = np.ones((5,5), np.uint8)
erosion = cv2.erode(img, kernel, iterations=1)
"""
    return erosion, code

def apply_manual(img_bgr):
    """
    Manuel Aşındırma = Minimum Filtresi
    Performans için resim küçültülerek işlenir.
    """
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # --- Performans İçin Küçültme ---
    scale_percent = 1.0
    h, w = img_bgr.shape[:2]
    max_dim = 200
    if max(h, w) > max_dim:
        scale_percent = max_dim / max(h, w)
        img_small = cv2.resize(img_bgr, (int(w*scale_percent), int(h*scale_percent)))
    else:
        img_small = img_bgr.copy()
        
    # --- Manuel İşlem ---
    k_size = 5
    pad = k_size // 2
    img_padded = cv2.copyMakeBorder(img_small, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    result_small = np.zeros_like(img_small)
    
    h_s, w_s = img_small.shape[:2]
    
    for i in range(h_s):
        for j in range(w_s):
            for k in range(3): # BGR Kanalları
                window = img_padded[i:i+k_size, j:j+k_size, k]
                # Erosion = Minimum Değer
                result_small[i,j,k] = np.min(window)
                
    code = """
# Manuel Erosion (Aşındırma)
# Penceredeki MİNİMUM değeri seç.
window = img[i:i+5, j:j+5]
pixel = np.min(window)
"""
    return result_small, code