import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV ile Gamma (Power-Law) Dönüşümü.
    Genelde 'LUT' (Look-Up Table) yöntemiyle yapılır çünkü çok hızlıdır.
    Gamma = 0.4 (Karanlık bölgeleri açar)
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    gamma = 0.4
    
    # OpenCV'de bu işlem için bir tablo (LUT) oluşturulur.
    # 0'dan 255'e kadar her sayının üssü önceden hesaplanır.
    # Formül: ((i / 255) ^ gamma) * 255
    invGamma = 1.0 / gamma # Formüldeki gamma etkisi
    
    # 0-255 arası değerler için tablo oluştur
    table = np.array([((i / 255.0) ** gamma) * 255
                      for i in np.arange(0, 256)]).astype("uint8")

    # LUT fonksiyonu ile tüm resme tabloyu uygula
    result_img = cv2.LUT(img_bgr, table)

    code = """
# OpenCV Gamma Correction (LUT Yöntemi)
# Hız için Look-Up Table kullanılır.
# Gamma = 0.4

table = np.array([((i / 255.0) ** 0.4) * 255
                  for i in range(256)]).astype("uint8")
result = cv2.LUT(img, table)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) Yöntem
    Formül: s = c * r ^ gamma
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    gamma = 0.4
    
    # 1. Normalizasyon (0-1 arasına çekme)
    # Pikselleri float yapıp 255'e bölüyoruz.
    img_float = img_bgr.astype(np.float32) / 255.0
    
    # 2. Üs Alma (Power)
    # Formül: s = r ^ gamma (c genelde 1 alınır)
    corrected = np.power(img_float, gamma)
    
    # 3. Geri Ölçekleme (0-255 arasına çekme)
    corrected = corrected * 255.0
    
    # 4. uint8 formatına çevirme
    result_img = np.clip(corrected, 0, 255).astype(np.uint8)

    code = """
# Manuel Gamma Dönüşümü
# Formül: s = r ^ gamma
# Önce 0-1 arasına normalize et, üs al, geri çarp.

img_norm = img / 255.0
res = np.power(img_norm, 0.4)
res = res * 255
"""
    return result_img, code