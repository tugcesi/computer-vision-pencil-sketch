import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

st.set_page_config(page_title="Karakalem Efekti", layout="centered")

st.title("🎨 Karakalem Efekti Dönüştürücü")
st.write("Fotoğrafınızı yükleyin ve karakalem efekti uygulamasını görmek için!")

# Sidebar'da ayarlar
st.sidebar.header("Ayarlar")
blur_size = st.sidebar.slider("Bulanıklık Seviyesi", 5, 51, 21, step=2)
contrast = st.sidebar.slider("Kontrast", 0.5, 3.0, 1.5, step=0.1)

# Fotoğraf yükleme
uploaded_file = st.file_uploader("Bir fotoğraf seçin", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Yüklenen fotoğrafı oku
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)
    
    # Gri tonlamaya çevir
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Negatifini al ve bulanıklaştır
    inverted = 255 - gray
    blurred = cv2.GaussianBlur(inverted, (blur_size, blur_size), 0)
    
    # Karakalem efekti oluştur
    sketch = cv2.divide(gray, 255 - blurred + 1, scale=256.0)
    
    # Kontrast uygula
    sketch = np.uint8(np.clip(sketch * contrast, 0, 255))
    
    # Sonuçları göster
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Orijinal Fotoğraf")
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        st.image(image_rgb, use_container_width=True)
    
    with col2:
        st.subheader("Karakalem Efekti")
        st.image(sketch, use_container_width=True, channels="GRAY")
    
    # İndir butonları
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        # Orijinal fotoğrafı indir
        _, buffer_original = cv2.imencode('.jpg', image)
        st.download_button(
            label="📥 Orijinali İndir",
            data=buffer_original.tobytes(),
            file_name="cat_original.jpg",
            mime="image/jpeg"
        )
    
    with col2:
        # Sketch'i indir
        _, buffer_sketch = cv2.imencode('.jpg', sketch)
        st.download_button(
            label="📥 Sketch'i İndir",
            data=buffer_sketch.tobytes(),
            file_name="cat_sketch.jpg",
            mime="image/jpeg"
        )
    
    # İstatistikler
    st.divider()
    st.subheader("📊 İstatistikler")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Orijinal Boyutu", f"{image.shape[0]} x {image.shape[1]} px")
    with col2:
        st.metric("Kontrast Seviyesi", f"{contrast:.1f}x")

else:
    st.info("👆 Lütfen yukarıdan bir fotoğraf seçin")
    
    # Örnek kullanım
    st.subheader("Nasıl Kullanılır?")
    st.write("""
    1. **Fotoğraf Yükle**: Bir fotoğraf seçin (JPG veya PNG)
    2. **Ayarları Düzenle**: Sol taraftan bulanıklık ve kontrast ayarlarını yapın
    3. **Sonuçları Gör**: Orijinal ve karakalem versiyonlarını karşılaştırın
    4. **İndir**: İstediğiniz görüntüyü indir düğmesi ile indirin
    """)