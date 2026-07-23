# algorithms/grayscale.py
import cv2
import numpy as np

def apply_opencv(img_bgr):
    """
    OpenCV kullanarak griye çevirir.
    Dönüş: (İşlenmiş Resim, Kod Stringi)
    """
    if img_bgr is None:
        return None, "Resim yok"

    # İşlem
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Arayüzde renkli görebilmek için tekrar 3 kanala çeviriyoruz (görünüm gri kalır)
    result_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

    code = """
# OpenCV Kodu
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) yöntemle griye çevirir.
    Dönüş: (İşlenmiş Resim, Kod Stringi)
    """
    if img_bgr is None:
        return None, "Resim yok"

    # İşlem: Formül Y = 0.299*R + 0.587*G + 0.114*B
    # OpenCV'de kanal sırası B-G-R'dir.
    B = img_bgr[:,:,0]
    G = img_bgr[:,:,1]
    R = img_bgr[:,:,2]

    # Matris çarpımı
    gray = 0.114 * B + 0.587 * G + 0.299 * R
    gray = gray.astype(np.uint8)

    # Görüntüleme için 3 kanala çevir
    result_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

    code = """
# Manuel Kod (NumPy)
# Formül: Y = 0.299*R + 0.587*G + 0.114*B

B, G, R = img[:,:,0], img[:,:,1], img[:,:,2]
gray = 0.114 * B + 0.587 * G + 0.299 * R
gray = gray.astype(np.uint8)
"""
    return result_img, code