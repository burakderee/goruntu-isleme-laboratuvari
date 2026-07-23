import cv2
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas

def plot_to_image(figure):
    """
    Matplotlib grafiğini OpenCV resmine (numpy array) çevirir.
    Böylece arayüzde gösterebiliriz.
    """
    canvas = FigureCanvas(figure)
    canvas.draw()
    
    # Grafiği RGB resmine dönüştür
    buf = canvas.buffer_rgba()
    img_array = np.asarray(buf)
    
    # RGBA -> BGR (OpenCV formatı)
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGR)
    return img_bgr

def apply_opencv(img_bgr):
    """
    OpenCV (cv2.calcHist) kullanarak histogram hesaplar ve çizer.
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # --- OpenCV İşlemi ---
    # calcHist(resimler, kanallar, maske, bin_sayısı, aralık)
    hist_vals = cv2.calcHist([gray], [0], None, [256], [0, 256])
    
    # --- Görselleştirme (Plotting) ---
    fig = Figure(figsize=(4, 4), dpi=100)
    ax = fig.add_subplot(111)
    
    ax.plot(hist_vals, color='black')
    ax.set_title("OpenCV Histogram (Line)")
    ax.set_xlabel("Piksel Değeri (0-255)")
    ax.set_ylabel("Adet")
    ax.grid(True, alpha=0.3)
    
    result_img = plot_to_image(fig)

    code = """
# OpenCV Histogram
# calcHist fonksiyonu kullanılır.

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

# Sonrasında Matplotlib ile çizdirilir.
"""
    return result_img, code

def apply_manual(img_bgr):
    """
    Manuel (NumPy) Yöntem
    Pikselleri tek tek sayarak histogram oluşturur.
    """
    if img_bgr is None:
        return None, "Hata: Resim Yok"

    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # --- Manuel Hesaplama ---
    # Resmi düzleştir (tek boyutlu dizi yap)
    flat = gray.ravel()
    
    # NumPy'ın histogram fonksiyonu aslında manuel sayma işleminin
    # optimize edilmiş halidir. (Bin Count mantığı)
    counts, bins = np.histogram(flat, 256, [0, 256])
    
    # --- Görselleştirme (Bar Chart) ---
    # Manuel yöntemi göstermek için 'Bar' (çubuk) grafiği kullanalım
    fig = Figure(figsize=(4, 4), dpi=100)
    ax = fig.add_subplot(111)
    
    ax.bar(range(256), counts, width=1, color='gray')
    ax.set_title("Manuel Histogram (Bar)")
    ax.set_xlabel("Piksel Değeri")
    ax.grid(True, alpha=0.3)
    
    result_img = plot_to_image(fig)

    code = """
# Manuel Histogram (NumPy)
# Resmi düzleştir ve değerleri say.

flat = gray.ravel()
counts, bins = np.histogram(flat, 256, [0, 256])

# Matplotlib 'bar' grafiği ile çizilir.
"""
    return result_img, code