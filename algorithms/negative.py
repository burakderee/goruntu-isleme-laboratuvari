import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV ile Negatif Görüntü
    Fonksiyon: cv2.bitwise_not()
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # OpenCV'nin bit tersleme fonksiyonu (0->1, 1->0 yapar)
    # Bu işlem matematiksel olarak (255 - piksel) ile aynıdır.
    negative_img = cv2.bitwise_not(img_bgr)
    
    # Görüntüleme için BGR -> RGB (OpenCV zaten renkleri koruyarak ters çevirir)
    result_img = cv2.cvtColor(negative_img, cv2.COLOR_BGR2RGB)

    code = """
# OpenCV Negatif Alma
# bitwise_not fonksiyonu tüm bitleri ters çevirir.
# (255 - pixel) işlemiyle aynı sonucu verir.

negative = cv2.bitwise_not(img)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) Yöntem
    Formül: Yeni Piksel = 255 - Eski Piksel
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    # NumPy Broadcasting özelliği sayesinde
    # tek tek döngü kurmadan tüm matrisi 255'ten çıkarabiliriz.
    negative_img = 255 - img_bgr
    
    result_img = cv2.cvtColor(negative_img, cv2.COLOR_BGR2RGB)

    code = """
# Manuel Negatif Alma
# Matematiksel Formül: Negatif = 255 - Orijinal
# NumPy sayesinde döngüye gerek kalmadan:

negative = 255 - img
"""
    return result_img, code