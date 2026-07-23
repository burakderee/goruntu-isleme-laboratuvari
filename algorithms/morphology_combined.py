import cv2
import numpy as np
from algorithms import opening, closing

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    kernel = np.ones((5,5), np.uint8)
    
    # 1. Açma (Opening) uygula
    step1 = cv2.morphologyEx(img_bgr, cv2.MORPH_OPEN, kernel)
    
    # 2. Sonuca Kapama (Closing) uygula
    result = cv2.morphologyEx(step1, cv2.MORPH_CLOSE, kernel)
    
    code = """
# OpenCV Açma + Kapama (Smoothing)
# Amaç: Hem dış hem iç gürültüyü temizlemek.

opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
final  = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)
"""
    return result, code

def apply_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # Manuel Açma fonksiyonunu çağır
    step1, _ = opening.apply_manual(img_bgr)
    
    # Sonucu Manuel Kapama fonksiyonuna ver
    result, _ = closing.apply_manual(step1)
    
    code = """
# Manuel Smoothing
# Açma ve Kapama fonksiyonlarını ardışık çağır.
res = apply_closing(apply_opening(img))
"""
    return result, code