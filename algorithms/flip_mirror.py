import cv2
import numpy as np

# --- 1. AYNALAMA (HORIZONTAL FLIP) ---
def apply_mirror_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    flipped = cv2.flip(img_bgr, 1)
    
    # DÜZELTME: BGR -> RGB çevirimi
    flipped = cv2.cvtColor(flipped, cv2.COLOR_BGR2RGB)
    
    code = """
# OpenCV Aynalama
flipped = cv2.flip(img, 1)
"""
    return flipped, code

def apply_mirror_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    flipped = img_bgr[:, ::-1, :]
    
    # DÜZELTME: BGR -> RGB çevirimi
    flipped = cv2.cvtColor(flipped, cv2.COLOR_BGR2RGB)
    
    code = """
# Manuel Aynalama
flipped = img[:, ::-1, :]
"""
    return flipped, code

# --- 2. TERS ÇEVİRME (VERTICAL FLIP) ---
def apply_flip_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    flipped = cv2.flip(img_bgr, 0)
    
    # DÜZELTME: BGR -> RGB çevirimi
    flipped = cv2.cvtColor(flipped, cv2.COLOR_BGR2RGB)
    
    code = """
# OpenCV Ters Çevirme
flipped = cv2.flip(img, 0)
"""
    return flipped, code

def apply_flip_manual(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    flipped = img_bgr[::-1, :, :]
    
    # DÜZELTME: BGR -> RGB çevirimi
    flipped = cv2.cvtColor(flipped, cv2.COLOR_BGR2RGB)
    
    code = """
# Manuel Ters Çevirme
flipped = img[::-1, :, :]
"""
    return flipped, code