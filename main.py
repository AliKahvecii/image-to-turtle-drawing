import cv2
import turtle
import os
import numpy as np
from tkinter import filedialog
from tkinter import Tk

def draw_image(image_path):
    """
    Görseli OpenCV ile işler, kenarları tespit eder ve Turtle ile çizer.
    Türkçe karakterli dosya yolları için geliştirilmiş okuma yöntemi içerir.
    """
    # 1. Görselin varlığını kontrol et
    if not os.path.exists(image_path):
        print(f"Hata: '{image_path}' dosyası bulunamadı!")
        return

    # 2. Görseli yükle ve işle (Türkçe karakter sorununa karşı güvenli yöntem)
    try:
        # Dosyayı binary olarak oku ve numpy dizisine çevir
        with open(image_path, "rb") as f:
            chunk = f.read()
            chunk_arr = np.frombuffer(chunk, dtype=np.uint8)
            img = cv2.imdecode(chunk_arr, cv2.IMREAD_COLOR)
    except Exception as e:
        print(f"Okuma hatası: {e}")
        return

    if img is None:
        print("Hata: Görsel yüklenemedi. Formatı veya dosya yolunu kontrol edin.")
        return

    # Gri tonlamaya çevir (Kenar tespiti için gerekli)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Canny Kenar Tespiti (Edge Detection)
    edged = cv2.Canny(gray, 100, 200)
    
    # Konturları (çizgi yollarını) bul
    contours, _ = cv2.findContours(edged, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

    # 3. Turtle (Kaplumbağa) Ayarları
    height, width = img.shape[:2]
    screen = turtle.Screen()
    # Ekran boyutunu resme göre ayarla
    screen.setup(width=width + 100, height=height + 100)
    screen.title(f"Çiziliyor: {os.path.basename(image_path)}")
    screen.bgcolor("white")
    
    t = turtle.Turtle()
    t.speed(0)          # En yüksek hız
    t.pensize(1)        # Çizgi kalınlığı
    t.color("black")    # Çizgi rengi
    
    # Çizim hızını artırmak için tracer kullan
    screen.tracer(5, 0) 
    
    # 4. Çizim İşlemi
    print(f"Toplam {len(contours)} kontur bulundu. Çizim başlıyor...")
    
    for contour in contours:
        t.penup()
        for i, point in enumerate(contour):
            # Koordinat dönüşümü (OpenCV -> Turtle)
            x = point[0][0] - (width / 2)
            y = (height / 2) - point[0][1]
            
            t.goto(x, y)
            
            if i == 0:
                t.pendown()
        
        # Her kontur sonunda ekranı güncelle
        screen.update()

    t.hideturtle()
    print("Çizim başarıyla tamamlandı!")
    screen.mainloop()

if __name__ == "__main__":
    # Görsel seçimi için dosya gezginini yapılandır
    root = Tk()
    root.withdraw() 
    root.attributes('-topmost', True) # Seçim penceresini en öne getir
    
    print("Lütfen çizilmesini istediğiniz görseli seçin...")
    selected_file = filedialog.askopenfilename(
        title="Bir Görsel Seçin",
        filetypes=[("Görsel Dosyaları", "*.png *.jpg *.jpeg *.bmp")]
    )
    
    if selected_file:
        # Dosya yolunu normalize et
        selected_file = os.path.normpath(selected_file)
        draw_image(selected_file)
    else:
        print("Dosya seçilmedi, program kapatılıyor.")