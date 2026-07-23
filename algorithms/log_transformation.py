import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV'nin matematik fonksiyonlarını (cv2.log) kullanarak yapar.
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # Logaritma ondalıklı sayı üretir, o yüzden float32'ye çeviriyoruz
    img_float = np.float32(img_bgr)
    
    # 1. Formül: log(1 + r)
    # cv2.add ile her piksele 1 ekliyoruz
    img_plus_1 = cv2.add(img_float, 1.0)
    
    # cv2.log ile logaritmasını alıyoruz
    log_image = cv2.log(img_plus_1)
    
    # 2. Normalizasyon (c katsayısı yerine OpenCV'nin normalize fonksiyonunu kullanıyoruz)
    # Görüntüyü 0 ile 255 arasına sığdırır.
    result_img = cv2.normalize(log_image, None, 0, 255, cv2.NORM_MINMAX)
    
    # Sonucu uint8 (resim formatı) yap
    result_img = cv2.convertScaleAbs(result_img)

    code = """
# OpenCV Log Transformation
# s = c * log(1 + r)

img_float = np.float32(img)
log_image = cv2.log(img_float + 1)
result = cv2.normalize(log_image, None, 0, 255, cv2.NORM_MINMAX)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) Yöntem
    Ders notundaki formülü birebir uygular: s = c * log(1 + r)
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # Hesaplama için float'a çevir
    img_float = img_bgr.astype(np.float32)
    
    # c sabitini hesapla: 255 / log(1 + max_pixel_degeri)
    # Bu, sonucun ekran dışına taşmamasını sağlar.
    c = 255 / np.log(1 + np.max(img_float))
    
    # Formülü uygula: s = c * log(1 + r)
    log_image = c * np.log(1 + img_float)
    
    # Veri tipini tekrar resim formatına çevir (uint8)
    log_image = np.array(log_image, dtype=np.uint8)
    
    result_img = cv2.cvtColor(log_image, cv2.COLOR_BGR2RGB) # Sadece gösterim için RGB yapıyoruz

    code = """
# Manuel Log Transformation
# Formül: s = c * log(1 + r)

c = 255 / np.log(1 + np.max(img))
log_image = c * np.log(1 + img)
"""
    return result_img, code