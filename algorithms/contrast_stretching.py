import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV'de bu işleme 'Min-Max Normalization' denir.
    normalize fonksiyonu kullanılır.
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # Renkli resimlerde her kanalı ayrı ayrı germek renkleri bozabilir.
    # Ancak basit germe işlemi için doğrudan uygulanabilir.
    # OpenCV, min ve max değerleri otomatik bulup 0-255 arasına yayar.
    result_img = cv2.normalize(img_bgr, None, 0, 255, cv2.NORM_MINMAX)

    code = """
# OpenCV Contrast Stretching (Normalization)
# Resimdeki min ve max değerleri 0-255 aralığına genişletir.

result = cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel Yöntem
    Formül: New = (Old - Min) * (255 / (Max - Min))
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    img_float = img_bgr.astype(np.float32)
    
    # En küçük ve en büyük piksel değerini bul
    min_val = np.min(img_float)
    max_val = np.max(img_float)
    
    # Sıfıra bölme hatasını önle (Simsiyah veya bembeyaz resimse)
    if max_val - min_val == 0:
        return img_bgr, "# Resim tek renk, işlem yapılmadı."

    # Formülü Uygula
    # 1. Önce minimum değeri çıkar (0'a çek)
    # 2. Sonra aradaki farka böl (0-1 arasına çek)
    # 3. 255 ile çarp
    stretched = (img_float - min_val) * (255.0 / (max_val - min_val))
    
    result_img = stretched.astype(np.uint8)

    code = """
# Manuel Kontrast Germe
# Formül: (Piksel - Min) * (255 / (Max - Min))

min_val = np.min(img)
max_val = np.max(img)
res = (img - min_val) * (255.0 / (max_val - min_val))
"""
    return result_img, code