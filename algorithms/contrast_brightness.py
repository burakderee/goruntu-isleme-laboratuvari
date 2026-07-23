import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV ile Parlaklık ve Kontrast Ayarı
    Alpha (Kontrast) = 1.5
    Beta (Parlaklık) = 50
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # convertScaleAbs fonksiyonu çarpma ve toplama işlemini yapar,
    # sonucu otomatik olarak 0-255 arasına sıkıştırır (clip).
    result_img = cv2.convertScaleAbs(img_bgr, alpha=1.5, beta=50)

    code = """
# OpenCV convertScaleAbs
# Formül: alpha*pixel + beta
# Alpha=1.5 (Kontrast), Beta=50 (Parlaklık)

result = cv2.convertScaleAbs(img, alpha=1.5, beta=50)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) Yöntem
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # 1. İşlem yapmak için float'a çeviriyoruz (Taşma olmaması için)
    img_float = img_bgr.astype(np.float32)
    
    # 2. Formülü uygula: Piksel * Alpha + Beta
    alpha = 1.5
    beta = 50
    adjusted = img_float * alpha + beta
    
    # 3. KIRPILMA (CLIPPING) - ÇOK ÖNEMLİ!
    # 0'dan küçükleri 0, 255'ten büyükleri 255 yap.
    adjusted = np.clip(adjusted, 0, 255)
    
    # 4. Tekrar resim formatına (uint8) çevir
    result_img = adjusted.astype(np.uint8)

    code = """
# Manuel Yöntem
# Taşmayı önlemek için önce float'a çevir, sonra kırp.

img_float = img.astype(np.float32)
res = img_float * 1.5 + 50
res = np.clip(res, 0, 255) # 0-255 arasına sabitle
res = res.astype(np.uint8)
"""
    return result_img, code