import cv2
import numpy as np

# --- ZOOM IN (YAKINLAŞTIRMA - 2x) ---
def apply_zoom_in_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    zoomed = cv2.resize(img_bgr, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_LINEAR)
    
    # DÜZELTME:
    zoomed = cv2.cvtColor(zoomed, cv2.COLOR_BGR2RGB)
    
    code = """
# OpenCV Zoom In (2x)
zoomed = cv2.resize(img, None, fx=2, fy=2)
"""
    return zoomed, code

def apply_zoom_in_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    temp = np.repeat(img_bgr, 2, axis=0)
    zoomed = np.repeat(temp, 2, axis=1)
    
    # DÜZELTME:
    zoomed = cv2.cvtColor(zoomed, cv2.COLOR_BGR2RGB)
    
    code = """
# Manuel Zoom In
temp = np.repeat(img, 2, axis=0)
zoomed = np.repeat(temp, 2, axis=1)
"""
    return zoomed, code

# --- ZOOM OUT (UZAKLAŞTIRMA - 0.5x) ---
def apply_zoom_out_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    zoomed = cv2.resize(img_bgr, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    
    # DÜZELTME:
    zoomed = cv2.cvtColor(zoomed, cv2.COLOR_BGR2RGB)
    
    code = """
# OpenCV Zoom Out
zoomed = cv2.resize(img, None, fx=0.5, fy=0.5)
"""
    return zoomed, code

def apply_zoom_out_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    zoomed = img_bgr[::2, ::2, :]
    
    # DÜZELTME:
    zoomed = cv2.cvtColor(zoomed, cv2.COLOR_BGR2RGB)
    
    code = """
# Manuel Zoom Out
zoomed = img[::2, ::2, :]
"""
    return zoomed, code