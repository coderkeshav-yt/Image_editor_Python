# 🖼️ Image Processing Toolkit

A **comprehensive Python-based image processing tool** featuring AI-powered upscaling, background removal, format conversion, resizing, and compression. Built with an intuitive command-line interface and file dialog integration for seamless workflow.

✨ Key Features

### 🔄 **Format Conversion**
- Convert between **PNG, JPEG, WEBP, BMP** formats
- Automatic color mode handling (RGBA → RGB for JPEG)
- Preserves image quality during conversion

### 📏 **Smart Resizing** 
- Custom width/height input with **aspect ratio preservation**
- Maintains image quality with **LANCZOS resampling**
- Flexible sizing options (set width OR height, auto-calculate other)

### 🗜️ **JPEG Compression**
- Quality control from **1-95** for optimal file size
- **Optimize flag** for maximum compression efficiency
- Automatic RGB conversion for transparency-enabled formats

### 🚀 **AI-Powered 4x Upscaling**
- Uses **ESPCN deep learning model** for intelligent upscaling
- **4x resolution enhancement** with neural network processing
- Preserves details better than traditional interpolation methods

### 🎭 **Background Removal**
- **AI-powered background removal** using rembg library
- Automatic subject detection and isolation
- Outputs transparent PNG files for easy compositing

---

## 🛠️ Installation & Setup

### Prerequisites
```bash
# Install required packages
pip install opencv-python pillow rembg
```

### AI Model Setup (for Upscaling)
1. Download **ESPCN_x4.pb** model file
2. Place it in the same directory as `main.py`
3. The script will automatically detect and use the model

### Quick Start
```bash
# Run the application
python main.py
```

***

## 🎯 Usage Guide

### Menu Navigation
The toolkit presents an interactive menu with 6 options:

1. **Convert Image Format** - Change file type between supported formats
2. **Resize Image** - Adjust dimensions with aspect ratio options  
3. **Compress Image** - Reduce JPEG file size with quality control
4. **Upscale Image** - AI-enhance resolution by 4x using neural networks
5. **Remove Background** - Extract subjects with transparent backgrounds
6. **Exit** - Close the application

### File Operations
- **File Selection:** GUI dialog for easy image browsing
- **Save Location:** Choose output directory and filename
- **Supported Formats:** PNG, JPEG, WEBP, BMP input/output

***


## 🔧 Technical Details

### Core Libraries
- **OpenCV** - AI upscaling and advanced image processing
- **PIL/Pillow** - Format conversion, resizing, compression
- **rembg** - Neural network-based background removal
- **Tkinter** - Cross-platform file dialog integration

### Image Processing
- **LANCZOS resampling** for high-quality resizing
- **Aspect ratio preservation** algorithms
- **Color space conversion** (RGBA/P → RGB when needed)
- **Quality optimization** for compression workflows

---

## 📊 Performance Features

- **Memory efficient** 
- **Error resilient** 
- **Cross-platform** 
- **Batch-ready**




### Professional Workflows
- **Web optimization** - Compress images for faster loading
- **Print preparation** - Upscale low-res images for high-DPI output
- **E-commerce** - Remove backgrounds for product photography
- **Digital art** - Convert between formats for different platforms



## 📁 File Structure
```
├── main.py              # Main application script
├── ESPCN_x4.pb         # AI upscaling model (download separately)
└── README.md           # This documentation
```


## 📜 License

This project is licensed under the **MIT License** - free to use, modify, and distribute.


**Made with ❤️ for creators, developers, and digital artists by Keshav Singh**



