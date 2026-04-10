# 🎨 Computer Vision - Pencil Sketch

Bu proje, fotoğrafları **karakalem çizim efektine** dönüştüren bir Python uygulamasıdır. OpenCV kullanarak görüntü işleme teknikleriyle gerçekçi karakalem efekti oluşturur.

## 📁 Proje Yapısı

```
computer-vision-pencil-sketch/
├── app.py                  # Streamlit web uygulaması
├── PencilSketch.ipynb      # Jupyter Notebook analizi
├── bukalemun.jpg           # Örnek görüntü 1
├── bukalemun_sketch.jpg    # Örnek sonuç 1
├── cat.jpg                 # Örnek görüntü 2
├── cat_sketch.jpg          # Örnek sonuç 2
├── inek.jpg                # Örnek görüntü 3
├── inek_sketch.jpg         # Örnek sonuç 3
├── requirements.txt        # Python bağımlılıkları
└── README.md               # Proje dokümantasyonu
```

## 🚀 Kurulum

### 1. Repoyu klonlayın
```bash
git clone https://github.com/tugcesi/computer-vision-pencil-sketch.git
cd computer-vision-pencil-sketch
```

### 2. Bağımlılıkları yükleyin
```bash
pip install -r requirements.txt
```

## ▶️ Kullanım

### Streamlit Uygulaması
```bash
streamlit run app.py
```
Tarayıcınızda `http://localhost:8501` adresine gidin.

### Jupyter Notebook
```bash
jupyter notebook PencilSketch.ipynb
```

## 🛠️ Özellikler

- 🖼️ Görüntü yükleme (JPG, PNG)
- ✏️ Gerçek zamanlı karakalem efekti dönüşümü
- 🎛️ Ayarlanabilir bulanıklık seviyesi (Gaussian Blur)
- 🎚️ Ayarlanabilir kontrast kontrolü
- 📥 Orijinal ve sketch görüntülerini indirme
- 📊 Görüntü istatistikleri

## ⚙️ Nasıl Çalışır?

1. Görüntü gri tonlamaya çevrilir
2. Gri görüntünün negatifi alınır
3. Negatif görüntüye Gaussian Blur uygulanır
4. Orijinal gri görüntü, bulanık negatif ile bölünerek sketch elde edilir
5. Kontrast ayarı uygulanır

## 📦 Gereksinimler

- Python 3.8+
- OpenCV
- Streamlit
- NumPy
- Pillow

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.