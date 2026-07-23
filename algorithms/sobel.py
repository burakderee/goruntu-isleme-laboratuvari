import cv2
import numpy as np

# --- YATAY SOBEL (Gx) ---
def apply_sobel_x_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Sobel(src, ddepth, dx=1, dy=0) -> X yönü
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    abs_sobelx = cv2.convertScaleAbs(sobelx)
    
    return cv2.cvtColor(abs_sobelx, cv2.COLOR_GRAY2RGB), "sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0)"

def apply_sobel_x_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Manuel Gx Kerneli: Dikey çizgileri bulur
    # [[-1, 0, 1],
    #  [-2, 0, 2],
    #  [-1, 0, 1]]
    gx_kernel = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float32)
    
    filtered = cv2.filter2D(gray, cv2.CV_64F, gx_kernel)
    result = cv2.convertScaleAbs(filtered)
    
    return cv2.cvtColor(result, cv2.COLOR_GRAY2RGB), "kernel_gx = [[-1,0,1],[-2,0,2],[-1,0,1]]"

# --- DİKEY SOBEL (Gy) ---
def apply_sobel_y_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Sobel(src, ddepth, dx=0, dy=1) -> Y yönü
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    abs_sobely = cv2.convertScaleAbs(sobely)
    
    return cv2.cvtColor(abs_sobely, cv2.COLOR_GRAY2RGB), "sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1)"

def apply_sobel_y_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Manuel Gy Kerneli: Yatay çizgileri bulur
    # [[-1, -2, -1],
    #  [ 0,  0,  0],
    #  [ 1,  2,  1]]
    gy_kernel = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float32)
    
    filtered = cv2.filter2D(gray, cv2.CV_64F, gy_kernel)
    result = cv2.convertScaleAbs(filtered)
    
    return cv2.cvtColor(result, cv2.COLOR_GRAY2RGB), "kernel_gy = [[-1,-2,-1],[0,0,0],[1,2,1]]"