import cv2
import numpy as np
# Kod tekrarını önlemek için diğer modülleri çağırıyoruz
from algorithms import erosion, dilation

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    kernel = np.ones((5,5), np.uint8)
    # Morphological Opening
    opening = cv2.morphologyEx(img_bgr, cv2.MORPH_OPEN, kernel)
    
    code = """
# OpenCV Opening (Açma)
# Önce Erosion -> Sonra Dilation
opening = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
"""
    return opening, code

def apply_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # 1. Adım: Erosion yap
    eroded_img, _ = erosion.apply_manual(img_bgr)
    
    # 2. Adım: Çıkan sonuca Dilation yap
    opened_img, _ = dilation.apply_manual(eroded_img)
    
    code = """
# Manuel Opening
# 1. Erosion Fonksiyonunu Çağır
# 2. Çıktıyı Dilation Fonksiyonuna Ver
eroded = apply_erosion(img)
opened = apply_dilation(eroded)
"""
    return opened_img, code