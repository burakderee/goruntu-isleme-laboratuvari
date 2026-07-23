import cv2
import numpy as np

def apply_opencv(img_bgr):
    if img_bgr is None: return None, "Hata: Resim Yok"
    
    k_size = 5
    # OpenCV'nin C++ ile optimize edilmiş süper hızlı fonksiyonu
    blurred = cv2.medianBlur(img_bgr, k_size)
    
    code = f"""
# OpenCV Medyan Filtresi
# Tuz-Biber gürültüsünü temizler.
blurred = cv2.medianBlur(img, {k_size})
"""
    return blurred, code

def apply_manual(img_bgr):
    """
    Manuel yöntem döngülerle yapıldığı için ÇOK YAVAŞTIR.
    Bu yüzden donmayı önlemek için resmi geçici olarak küçültüp işlem yapacağız.
    """
    if img_bgr is None: return None, "Hata: Resim Yok"

    # --- PERFORMANS AYARI ---
    # Resmi işlem yapmadan önce küçültüyoruz (Max genişlik 200px olsun)
    # Bu sayede döngü milyonlarca kez değil, binlerce kez döner ve donmaz.
    scale_percent = 1.0
    height, width = img_bgr.shape[:2]
    max_dim = 200 # İşlem yapılacak maksimum boyut
    
    if width > max_dim or height > max_dim:
        if width > height:
            scale_percent = max_dim / width
        else:
            scale_percent = max_dim / height
            
        new_width = int(width * scale_percent)
        new_height = int(height * scale_percent)
        img_small = cv2.resize(img_bgr, (new_width, new_height))
    else:
        img_small = img_bgr.copy()

    # --- MANUEL İŞLEM (Küçük Resim Üzerinde) ---
    k_small = 3
    pad = k_small // 2
    
    # Kenarları doldur
    img_padded = cv2.copyMakeBorder(img_small, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    result_small = np.zeros_like(img_small)
    h, w = img_small.shape[:2]
    
    # Renkli mi Siyah Beyaz mı kontrolü
    if len(img_small.shape) == 3:
        channels = 3
    else:
        channels = 1
        img_padded = img_padded[:, :, np.newaxis] # Boyut ekle
        result_small = result_small[:, :, np.newaxis]

    # Piksel piksel gez (Artık resim küçük olduğu için hızlı biter)
    for i in range(h):
        for j in range(w):
            for k in range(channels):
                # Pencereyi kes
                window = img_padded[i:i+k_small, j:j+k_small, k]
                # Sırala ve ortadakini al (Medyan mantığı)
                # flatten() tek boyuta indirir, sort() sıralar
                sorted_vals = np.sort(window.flatten())
                median_val = sorted_vals[len(sorted_vals)//2]
                
                result_small[i, j, k] = median_val

    # Sonucu tekrar kullanıcıya göstermek için büyütelim mi? 
    # Pikselleşme görünmesi mantığı anlamak için iyidir, olduğu gibi bırakıyoruz.
    # Ancak arayüzde çok küçük kalmasın diye resize ile değil, 
    # main.py zaten display ederken pencereye sığdırıyor.
    
    # Eğer siyah beyazsa boyutu düzelt
    if channels == 1:
        result_small = result_small.reshape((h, w))

    code = """
# Manuel Medyan (Optimize Edildi)
# Performans için resim küçültülerek işlendi.
# Mantık: Her pikselin komşularını al, sırala, ortadakini seç.

window = img[i:i+3, j:j+3]
sorted_vals = np.sort(window.flatten())
median = sorted_vals[4] # Ortadaki eleman
"""
    return result_small, code