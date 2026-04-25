# 💵 PHP-Bill-Counter

A real-time Philippine Peso bill detection and counting system using YOLOv11 object detection. This project detects and identifies Philippine peso bills from a live webcam feed, automatically calculates their total value, and displays it in real-time with visual bounding boxes and labels.

## ✨ Features

- **🎯 Real-time Detection**: Uses YOLOv11 to detect peso bills (20, 50, 100, 200, 500, 1000 PHP)
- **📹 Live Webcam Feed**: Processes video stream from your webcam at 1280x720 resolution
- **💰 Instant Total Calculation**: Automatically sums up detected bills and displays total amount in PHP
- **📦 Visual Bounding Boxes**: Shows detection boxes and labels on the video feed with magenta rectangles
- **⚡ Fast Inference**: Optimized YOLOv11 model for real-time performance

## 📋 Project Overview

This project consists of three main components:

1. **🏷️ Roboflow** - Used for annotating and labeling Philippine peso bill images with precise bounding boxes
2. **☁️ Google Colab** - Used for training the YOLOv11 model on the annotated dataset
3. **🐍 Python Script** - Real-time detection and counting application using OpenCV and Ultralytics

## 📚 What You Get

- **best.pt** - Pre-trained YOLOv11 model weights optimized for Philippine peso bill detection
- **counter.py** - Production-ready Python script for real-time detection
- **README.md** - Complete documentation and setup guide

## 📦 Requirements

- **Python 3.8+**
- **OpenCV** (`cv2`) - For video capture and image processing
- **Ultralytics YOLOv11** (`ultralytics`) - For object detection
- **Webcam** - Connected and accessible from your system

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone https://github.com/tjbriza/PHP-Bill-Counter.git
cd PHP-Bill-Counter
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install opencv-python ultralytics
```

## 💡 Usage

**Run the counter script:**
```bash
python counter.py
```

**The application will:**
- Open a window titled "Philippine Peso Counter"
- Display the webcam feed with detection boxes around detected bills
- Show the total sum of detected bills in real-time at the top-left corner (in green text)
- Detect up to 6 denominations: 20, 50, 100, 200, 500, 1000 PHP
- Update calculations with each frame (typically 30 FPS)
- Press **'q'** to quit the application

## 💵 Supported Bill Denominations

| Denomination | Symbol |
|--------------|--------|
| 20 PHP       | ₱20    |
| 50 PHP       | ₱50    |
| 100 PHP      | ₱100   |
| 200 PHP      | ₱200   |
| 500 PHP      | ₱500   |
| 1000 PHP     | ₱1000  |

## 🤖 Model Details

| Property | Value |
|----------|-------|
| Model Architecture | YOLOv11 |
| Framework | Ultralytics |
| Model File | `best.pt` |
| Input Resolution | 640x640 (auto-scaled from 1280x720) |
| Training Data | Roboflow-annotated Philippine peso bill images |
| Inference Speed | Real-time on standard CPU/GPU |

## ⚙️ How It Works

1. **Capture**: Frames are captured from the webcam at 1280x720 resolution
2. **Inference**: Each frame is passed through the YOLOv11 model for detection
3. **Processing**: For each detected bill:
   - Draws a magenta bounding box around it
   - Labels it with the denomination (e.g., "100", "500")
   - Retrieves the corresponding PHP value
4. **Calculation**: Sums all detected bill values in the current frame
5. **Display**: Shows the total sum in green text at the top-left corner
6. **Loop**: Updates in real-time until the user presses 'q'

## 🎓 Training Your Own Model

To train your own YOLOv11 model on additional bill images:

1. **Annotate images** using [Roboflow](https://roboflow.com/):
   - Upload your PHP bill images
   - Manually draw bounding boxes around each bill
   - Label with denominations (20, 50, 100, 200, 500, 1000)

2. **Export dataset** from Roboflow in YOLOv11 format

3. **Train in Google Colab** using the Ultralytics notebook:
   ```python
   from ultralytics import YOLO
   
   # Load a pretrained model
   model = YOLO('yolov11n.pt')
   
   # Train the model
   results = model.train(data='dataset.yaml', epochs=100, imgsz=640)
   
   # Export best weights
   best_model = YOLO('runs/detect/train/weights/best.pt')
   ```

4. **Replace** `best.pt` with your newly trained model weights

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **No webcam detected** | Ensure your webcam is connected and accessible. Check device manager or system settings. |
| **Model not found** | Make sure `best.pt` is in the same directory as `counter.py` |
| **Low detection accuracy** | Train on more diverse bill images (different angles, lighting conditions, backgrounds) |
| **Poor performance/low FPS** | Close other applications or use a GPU-enabled environment |
| **Wrong denomination detected** | Ensure bills are clearly visible and not partially obscured |
| **Module not found errors** | Verify dependencies: `pip install opencv-python ultralytics` |

## 🔮 Future Improvements

- 🌍 Support for other currencies (USD, EUR, etc.)
- 📹 Batch processing for video files
- ⚡ Performance optimization for faster inference
- 🎨 GUI interface for easier interaction
- 📊 Statistics and history tracking
- 🎯 Confidence score display
- 💾 Export transaction history to CSV

## 📄 License

This project is open source and available under the **MIT License**.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Open issues for bugs or feature requests
- Submit pull requests with improvements
- Share training data or annotation suggestions

## 📧 Contact & Support

For questions or support, please open an issue on the [GitHub repository](https://github.com/tjbriza/PHP-Bill-Counter).

---

**Made with ❤️ for the Philippines** 🇵🇭
