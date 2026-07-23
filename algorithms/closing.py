import cv2
import numpy as np
from algorithms import erosion, dilation

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    kernel = np.ones((5,5), np.uint8)
    # Morphological Closing
    closing = cv2.morphologyEx(img_bgr, cv2.MORPH_CLOSE, kernel)
    
    code = """
# OpenCV Closing (Kapama)
# Önce Dilation -> Sonra Erosion
closing = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)
"""
    return closing, code

def apply_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # 1. Adım: Dilation yap
    dilated_img, _ = dilation.apply_manual(img_bgr)
    
    # 2. Adım: Çıkan sonuca Erosion yap
    closed_img, _ = erosion.apply_manual(dilated_img)
    
    code = """
# Manuel Closing
# 1. Dilation Fonksiyonunu Çağır
# 2. Çıktıyı Erosion Fonksiyonuna Ver
dilated = apply_dilation(img)
closed = apply_erosion(dilated)
"""
    return closed_img, code