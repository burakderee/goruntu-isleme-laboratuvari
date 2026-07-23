import cv2
import numpy as np

# --- PREWITT YATAY (Gx) ---
def apply_prewitt_x(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Prewitt Gx Kerneli
    # [[-1, 0, 1],
    #  [-1, 0, 1],
    #  [-1, 0, 1]]
    kernel_x = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]], dtype=np.float32)
    
    # OpenCV'nin hazır Prewitt fonksiyonu yoktur, filter2D kullanılır.
    # Bu yüzden hem OpenCV hem Manuel kısımda mantık aynıdır.
    prewittx = cv2.filter2D(gray, cv2.CV_64F, kernel_x)
    result = cv2.convertScaleAbs(prewittx)
    result_rgb = cv2.cvtColor(result, cv2.COLOR_GRAY2RGB)
    
    code = """
# Prewitt X (Yatay)
# Kernel: [[-1,0,1], [-1,0,1], [-1,0,1]]
res = cv2.filter2D(gray, -1, kernel_x)
"""
    return result_rgb, code

# --- PREWITT DİKEY (Gy) ---
def apply_prewitt_y(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Prewitt Gy Kerneli
    # [[-1, -1, -1],
    #  [ 0,  0,  0],
    #  [ 1,  1,  1]]
    kernel_y = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]], dtype=np.float32)
    
    prewitty = cv2.filter2D(gray, cv2.CV_64F, kernel_y)
    result = cv2.convertScaleAbs(prewitty)
    result_rgb = cv2.cvtColor(result, cv2.COLOR_GRAY2RGB)
    
    code = """
# Prewitt Y (Dikey)
# Kernel: [[-1,-1,-1], [0,0,0], [1,1,1]]
res = cv2.filter2D(gray, -1, kernel_y)
"""
    return result_rgb, code