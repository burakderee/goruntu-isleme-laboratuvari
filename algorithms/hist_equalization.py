import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # Önce griye çevir
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Eşitleme işlemi
    equalized = cv2.equalizeHist(gray)
    
    # Gösterim için RGB yap
    result_img = cv2.cvtColor(equalized, cv2.COLOR_GRAY2RGB)

    code = """
# OpenCV Histogram Equalization
# Sadece tek kanallı (gri) resimlerde çalışır.

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
result = cv2.equalizeHist(gray)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel Yöntem (CDF - Kümülatif Dağılım Fonksiyonu ile)
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # 1. Histogram hesapla (Hangi pikselden kaç tane var)
    hist, bins = np.histogram(gray.flatten(), 256, [0,256])
    
    # 2. CDF hesapla (Birikimli toplam)
    cdf = hist.cumsum()
    
    # 3. CDF'yi Normalize et (0-255 arasına çek)
    # Maskeleme: 0 olan değerleri işlem dışı bırak (sıfıra bölmeyi önlemek için)
    cdf_m = np.ma.masked_equal(cdf, 0)
    
    # Eşitleme Formülü: (cdf - cdf_min) * 255 / (toplam_piksel - cdf_min)
    cdf_m = (cdf_m - cdf_m.min()) * 255 / (cdf_m.max() - cdf_m.min())
    
    # Maskelenmiş yerleri tekrar 0 yap
    cdf = np.ma.filled(cdf_m, 0).astype('uint8')
    
    # 4. Yeni değerleri resme uygula
    # Bu NumPy hilesidir: cdf tablosundaki değerleri resimdeki piksellere eşler.
    equalized = cdf[gray]
    
    result_img = cv2.cvtColor(equalized, cv2.COLOR_GRAY2RGB)

    code = """
# Manuel Histogram Eşitleme
# 1. Histogramı al -> 2. CDF (Birikimli Toplam) hesapla
# 3. CDF'yi normalize et -> 4. Pikselleri eşle

hist, _ = np.histogram(gray, 256, [0,256])
cdf = hist.cumsum()
cdf_norm = (cdf - cdf.min()) * 255 / (cdf.max() - cdf.min())
equalized_img = cdf_norm[gray]
"""
    return result_img, code