import cv2
import numpy as np

# --- 90 DERECE (SAAT YÖNÜNDE) ---
def apply_rotate_90_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    # ROTATE_90_CLOCKWISE: Saat yönünde 90
    rotated = cv2.rotate(img_bgr, cv2.ROTATE_90_CLOCKWISE)
    code = "rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)"
    return rotated, code

def apply_rotate_90_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    # Transpoz + Yatay Aynalama (Sütunları ters çevir)
    transposed = np.transpose(img_bgr, (1, 0, 2))
    rotated = transposed[:, ::-1, :]
    code = """
# Manuel 90 Derece
transposed = np.transpose(img, (1, 0, 2))
rotated = transposed[:, ::-1, :]
"""
    return rotated, code

# --- 270 DERECE (SAAT YÖNÜNDE) / 90 TERSİ ---
def apply_rotate_270_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # ROTATE_90_COUNTERCLOCKWISE: Saat yönünün tersine 90 (yani 270)
    rotated = cv2.rotate(img_bgr, cv2.ROTATE_90_COUNTERCLOCKWISE)
    
    code = """
# OpenCV 270 Derece (90 CCW)
# ROTATE_90_COUNTERCLOCKWISE kullanılır.
rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
"""
    return rotated, code

def apply_rotate_270_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    # MANUEL YÖNTEM: Transpoz + Dikey Aynalama (Satırları ters çevir)
    # 1. Transpoz al (Satır/Sütun yer değiştir)
    transposed = np.transpose(img_bgr, (1, 0, 2))
    
    # 2. Dikey Aynalama (Satırları tersten oku: [::-1])
    rotated = transposed[::-1, :, :]
    
    code = """
# Manuel 270 Derece
# Transpoz Al + Dikey Aynala (Satırları ters çevir)

transposed = np.transpose(img, (1, 0, 2))
rotated = transposed[::-1, :, :]
"""
    return rotated, code