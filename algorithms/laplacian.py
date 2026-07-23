import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    blur = cv2.GaussianBlur(img_bgr, (3, 3), 0)
    gray = cv2.cvtColor(blur, cv2.COLOR_BGR2GRAY)
    
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    

    result = cv2.convertScaleAbs(laplacian)
    
    result_img = cv2.cvtColor(result, cv2.COLOR_GRAY2RGB)
    
    code = """
# OpenCV Laplacian
# CV_64F ile negatif değerleri koru, sonra mutlak değer al.
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
laplacian = cv2.Laplacian(gray, cv2.CV_64F)
result = cv2.convertScaleAbs(laplacian)
"""
    return result_img, code

def apply_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    blur = cv2.GaussianBlur(img_bgr, (3, 3), 0)
    gray = cv2.cvtColor(blur, cv2.COLOR_BGR2GRAY)
    
    
    kernel = np.array([[0, 1, 0], 
                       [1, -4, 1], 
                       [0, 1, 0]], dtype=np.float32)
    
    gray_float = gray.astype(np.float64)
    
    filtered = cv2.filter2D(gray_float, -1, kernel)
    
    filtered = np.absolute(filtered)
    
    result = np.clip(filtered, 0, 255).astype(np.uint8)
    
    result_img = cv2.cvtColor(result, cv2.COLOR_GRAY2RGB)

    code = """
# Manuel Laplacian
# Veri kaybı olmaması için float64 kullanılır.
# Sonuçta mutlak değer (abs) alınır.

kernel = [[0, 1, 0], [1, -4, 1], [0, 1, 0]]
res_float = cv2.filter2D(gray_float, -1, kernel)
res = np.clip(np.absolute(res_float), 0, 255)
"""
    return result_img, code