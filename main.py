import customtkinter as ctk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
from PIL import Image
import os
from algorithms import grayscale
from algorithms import threshold
from algorithms import contrast_brightness
from algorithms import negative
from algorithms import log_transformation
from algorithms import power_law
from algorithms import histogram
from algorithms import contrast_stretching
from algorithms import hist_equalization
from algorithms import mean_filter      
from algorithms import gaussian_filter   
from algorithms import median_filter
from algorithms import laplacian
from algorithms import sharpening
from algorithms import sobel
from algorithms import prewitt
from algorithms import flip_mirror
from algorithms import zoom
from algorithms import erosion, dilation, opening, closing, morphology_combined
from algorithms import rotation

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class ModernImageApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Görüntü İşleme Laboratuvarı - Modüler Yapı")
        self.geometry("1400x800")
        
        self.original_image_cv = None
        self.current_image_path = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SOL PANEL ---
        self.sidebar_frame = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(2, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Modüler\nGörüntü İşleme", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.btn_load = ctk.CTkButton(self.sidebar_frame, text="Resim Yükle", command=self.load_image, fg_color="green", hover_color="darkgreen")
        self.btn_load.grid(row=1, column=0, padx=20, pady=10)

        self.scroll_frame = ctk.CTkScrollableFrame(self.sidebar_frame, label_text="İşlemler")
        self.scroll_frame.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")

        self.create_sidebar_buttons()

        self.main_content = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_content.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
        self.image_area = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.image_area.pack(fill="x", expand=True)

        self.lbl_orig = self.create_image_box(self.image_area, "Orijinal")
        self.lbl_opencv = self.create_image_box(self.image_area, "OpenCV")
        self.lbl_manual = self.create_image_box(self.image_area, "Manuel")

        self.code_tabs = ctk.CTkTabview(self.main_content, height=250)
        self.code_tabs.pack(fill="both", expand=True, pady=10)
        
        self.tab_cv = self.code_tabs.add("OpenCV Kodu")
        self.tab_man = self.code_tabs.add("Manuel Kod")
        
        self.txt_opencv = ctk.CTkTextbox(self.tab_cv, font=("Consolas", 14))
        self.txt_opencv.pack(fill="both", expand=True)
        
        self.txt_manual = ctk.CTkTextbox(self.tab_man, font=("Consolas", 14))
        self.txt_manual.pack(fill="both", expand=True)

    def create_sidebar_buttons(self):
        operations = [
            ("1. Griye Çevirme", self.run_grayscale),
            ("2. Eşikleme (Threshold)", self.run_threshold),
            ("3. Parlaklık ve Kontrast", self.run_contrast_brightness),
            ("4. Negatif Görüntü", self.run_negative),
            ("5. Logaritmik Dönüşüm", self.run_log_transform),
            ("6. Güç (Gamma) Dönüşümü", self.run_power_law),
            ("7. Histogram Çıkar", self.run_histogram),
            ("8. Kontrast Germe (Stretch)", self.run_stretching),    
            ("9. Histogram Eşitleme", self.run_equalization),
            ("10. Ortalama (Mean) Filtresi", self.run_mean_filter),
            ("11. Gauss (Gaussian) Filtresi", self.run_gaussian_filter),
            ("12. Medyan (Median) Filtresi", self.run_median_filter),
            ("13. Laplacian Filtresi", self.run_laplacian),
            ("14. Keskinleştirme (Gradient)", self.run_sharpening),
            ("15. Sobel - Yatay (Gx)", self.run_sobel_x),
            ("16. Sobel - Dikey (Gy)", self.run_sobel_y),
            ("17. Prewitt - Yatay (Gx)", self.run_prewitt_x),
            ("18. Prewitt - Dikey (Gy)", self.run_prewitt_y),
            ("19. Aynalama (Mirror)", self.run_mirror),
            ("20. Ters Çevirme (Flip)", self.run_flip_vertical),
            ("21. Yakınlaştırma (Zoom In 2x)", self.run_zoom_in),
            ("22. Uzaklaştırma (Zoom Out 0.5x)", self.run_zoom_out),
            ("23. Aşındırma (Erosion)", self.run_erosion),
            ("24. Yayma (Dilation)", self.run_dilation),
            ("25. Açma (Opening)", self.run_opening),
            ("26. Kapama (Closing)", self.run_closing),
            ("27. Açma + Kapama (Smoothing)", self.run_morphology_combined),
            ("28. 90° Döndürme (Rotation)", self.run_rotate_90),
            ("29. 270° Döndürme (Rotation)", self.run_rotate_270),
        ]

        for text, command in operations:
            btn = ctk.CTkButton(self.scroll_frame, text=text, command=command, anchor="w", fg_color="transparent", border_width=1, text_color=("gray10", "#DCE4EE"))
            btn.pack(fill="x", pady=2)

    def create_image_box(self, parent, title):
        frame = ctk.CTkFrame(parent)
        frame.pack(side="left", fill="both", expand=True, padx=5)
        ctk.CTkLabel(frame, text=title, font=("Arial", 12, "bold")).pack(pady=5)
        lbl_img = ctk.CTkLabel(frame, text="Resim Yok", text_color="gray")
        lbl_img.pack(expand=True)
        return lbl_img

    def read_image_universal(self, path):
        try:
            with open(path, "rb") as f:
                bytes_data = bytearray(f.read())
                numpy_array = np.asarray(bytes_data, dtype=np.uint8)
                return cv2.imdecode(numpy_array, cv2.IMREAD_COLOR)
        except:
            return None

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png *.jpeg")])
        if path:
            self.current_image_path = path
            self.original_image_cv = self.read_image_universal(path)
            if self.original_image_cv is not None:
                img_rgb = cv2.cvtColor(self.original_image_cv, cv2.COLOR_BGR2RGB)
                self.display_image(img_rgb, self.lbl_orig)

    def display_image(self, cv_img, label_widget):
        h, w = cv_img.shape[:2]
        img_pil = Image.fromarray(cv_img)
        my_image = ctk.CTkImage(light_image=img_pil, dark_image=img_pil, size=(300, 300 * h // w))
        label_widget.configure(image=my_image, text="")
        label_widget.image = my_image

    def placeholder_func(self):
        messagebox.showinfo("Bilgi", "Bu modül henüz yazılmadı.")

    
    def run_grayscale(self):
    
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        res_cv, code_cv = grayscale.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        res_man, code_man = grayscale.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)

    def run_threshold(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        # OpenCV Kısmı
        res_cv, code_cv = threshold.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        # Manuel Kısım
        res_man, code_man = threshold.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)

    def run_contrast_brightness(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        # OpenCV
        res_cv, code_cv = contrast_brightness.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        # Manuel
        res_man, code_man = contrast_brightness.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)
    
    def run_negative(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        # OpenCV
        res_cv, code_cv = negative.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        # Manuel
        res_man, code_man = negative.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)

    def run_log_transform(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        # OpenCV
        res_cv, code_cv = log_transformation.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        # Manuel
        res_man, code_man = log_transformation.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)

    def run_power_law(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        # OpenCV
        res_cv, code_cv = power_law.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        # Manuel
        res_man, code_man = power_law.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)
    
    def run_histogram(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Önce resim yükle!")
            return

        # OpenCV
        res_cv, code_cv = histogram.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end")
        self.txt_opencv.insert("end", code_cv)

        # Manuel
        res_man, code_man = histogram.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end")
        self.txt_manual.insert("end", code_man)

    def run_stretching(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Resim Yok!")
            return
        
        # Stretching
        res_cv, code_cv = contrast_stretching.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end"); self.txt_opencv.insert("end", code_cv)

        res_man, code_man = contrast_stretching.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end"); self.txt_manual.insert("end", code_man)

    def run_equalization(self):
        if self.original_image_cv is None:
            messagebox.showwarning("Hata", "Resim Yok!")
            return
            
        # Equalization
        res_cv, code_cv = hist_equalization.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end"); self.txt_opencv.insert("end", code_cv)

        res_man, code_man = hist_equalization.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end"); self.txt_manual.insert("end", code_man)
    def run_mean_filter(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        
        # MEAN FILTER Dosyasından çağırıyoruz
        res_cv, code_cv = mean_filter.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end"); self.txt_opencv.insert("end", code_cv)

        res_man, code_man = mean_filter.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end"); self.txt_manual.insert("end", code_man)

    def run_gaussian_filter(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        
        # GAUSSIAN FILTER Dosyasından çağırıyoruz
        res_cv, code_cv = gaussian_filter.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end"); self.txt_opencv.insert("end", code_cv)

        res_man, code_man = gaussian_filter.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end"); self.txt_manual.insert("end", code_man)

    def run_median_filter(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        
        # MEDIAN FILTER Dosyasından çağırıyoruz
        res_cv, code_cv = median_filter.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0", "end"); self.txt_opencv.insert("end", code_cv)
        
        # Manuel (Yavaş olabilir)
        res_man, code_man = median_filter.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0", "end"); self.txt_manual.insert("end", code_man)

    
    def run_laplacian(self):
        self.run_generic_algo(laplacian)
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = laplacian.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = laplacian.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_sharpening(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = sharpening.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = sharpening.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_sobel_x(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = sobel.apply_sobel_x_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = sobel.apply_sobel_x_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_sobel_y(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = sobel.apply_sobel_y_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = sobel.apply_sobel_y_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_prewitt_x(self):
        # Prewitt için tek fonksiyon yazdık (çünkü OpenCV ile Manuel aynı)
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res, code = prewitt.apply_prewitt_x(self.original_image_cv)
        self.display_image(res, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code)
        self.display_image(res, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code)

    def run_prewitt_y(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res, code = prewitt.apply_prewitt_y(self.original_image_cv)
        self.display_image(res, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code)
        self.display_image(res, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code)

    def run_mirror(self): # Aynalama
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = flip_mirror.apply_mirror_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = flip_mirror.apply_mirror_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_flip_vertical(self): # Ters Çevirme
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = flip_mirror.apply_flip_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = flip_mirror.apply_flip_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_zoom_in(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        
        # Boyutları görelim
        h, w = self.original_image_cv.shape[:2]
        print(f"\n--- ZOOM IN (YAKINLAŞTIRMA) ---")
        print(f"Orijinal Boyut: {w}x{h}")

        # OpenCV İşlemi
        res_cv, code_cv = zoom.apply_zoom_in_opencv(self.original_image_cv)
        h_cv, w_cv = res_cv.shape[:2]
        print(f"OpenCV Sonucu : {w_cv}x{h_cv} (2 Katına Çıktı)")
        
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)

        # Manuel İşlem
        res_man, code_man = zoom.apply_zoom_in_manual(self.original_image_cv)
        h_man, w_man = res_man.shape[:2]
        print(f"Manuel Sonuç  : {w_man}x{h_man} (2 Katına Çıktı)")
        
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_zoom_out(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return

        # Boyutları görelim
        h, w = self.original_image_cv.shape[:2]
        print(f"\n--- ZOOM OUT (UZAKLAŞTIRMA) ---")
        print(f"Orijinal Boyut: {w}x{h}")

        # OpenCV İşlemi
        res_cv, code_cv = zoom.apply_zoom_out_opencv(self.original_image_cv)
        h_cv, w_cv = res_cv.shape[:2]
        print(f"OpenCV Sonucu : {w_cv}x{h_cv} (Yarıya İndi)")
        
        self.display_image(res_cv, self.lbl_opencv)
        self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)

        # Manuel İşlem
        res_man, code_man = zoom.apply_zoom_out_manual(self.original_image_cv)
        h_man, w_man = res_man.shape[:2]
        print(f"Manuel Sonuç  : {w_man}x{h_man} (Yarıya İndi)")
        
        self.display_image(res_man, self.lbl_manual)
        self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_erosion(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = erosion.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = erosion.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_dilation(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = dilation.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = dilation.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_opening(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = opening.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = opening.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_closing(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = closing.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = closing.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_morphology_combined(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = morphology_combined.apply_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = morphology_combined.apply_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_rotate_90(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = rotation.apply_rotate_90_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = rotation.apply_rotate_90_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

    def run_rotate_270(self):
        if self.original_image_cv is None: messagebox.showwarning("Hata", "Resim Yok!"); return
        res_cv, code_cv = rotation.apply_rotate_270_opencv(self.original_image_cv)
        self.display_image(res_cv, self.lbl_opencv); self.txt_opencv.delete("1.0","end"); self.txt_opencv.insert("end", code_cv)
        res_man, code_man = rotation.apply_rotate_270_manual(self.original_image_cv)
        self.display_image(res_man, self.lbl_manual); self.txt_manual.delete("1.0","end"); self.txt_manual.insert("end", code_man)

if __name__ == "__main__":
    app = ModernImageApp()
    app.mainloop()