import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV ile Binary Threshold (Eşikleme) işlemi.
    Eşik değeri: 127 (Sabit)
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # Önce griye çevirmeliyiz (Threshold renkli resimde yapılmaz)
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Eşikleme Fonksiyonu: (Kaynak, Eşik, MaxDeğer, Tip)
    # 127'den büyük olanları 255 yap, gerisini 0 yap.
    _, thresh_img = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    # Arayüzde göstermek için RGB'ye çevir
    result_img = cv2.cvtColor(thresh_img, cv2.COLOR_GRAY2RGB)

    code = """
# OpenCV Threshold
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) yöntemle Eşikleme.
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # 1. Griye çevir (Formülümüzü hatırlayalım)
    B, G, R = img_bgr[:,:,0], img_bgr[:,:,1], img_bgr[:,:,2]
    gray = 0.114 * B + 0.587 * G + 0.299 * R
    
    # 2. NumPy ile Eşikleme (Vectorization)
    # For döngüsü yerine maskeleme kullanıyoruz (Çok daha hızlı)
    binary_img = np.zeros_like(gray) # Siyah bir tuval oluştur
    
    threshold_value = 127
    binary_img[gray > threshold_value] = 255 # Eşikten büyükleri beyaz yap
    binary_img[gray <= threshold_value] = 0  # (Zaten 0 ama açık olsun)

    binary_img = binary_img.astype(np.uint8)
    
    # Gösterim için RGB
    result_img = cv2.cvtColor(binary_img, cv2.COLOR_GRAY2RGB)

    code = """
# Manuel Threshold (NumPy Maskeleme)
# Piksel > 127 ise 255, değilse 0

gray = 0.114*B + 0.587*G + 0.299*R
binary = np.zeros_like(gray)
binary[gray > 127] = 255
"""
    return result_img, code