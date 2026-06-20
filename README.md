# Deepfake Detector

An interactive, educational Flask web application that allows users to upload media (images or videos) and analyze them to detect AI-generated forgeries or face-swaps. The app combines modern web designs with scientific pixel diagnostics and deep learning fallbacks.

## 🚀 Key Features

- **Upload & Scan**: Supports dragging-and-dropping image formats (`JPG`, `PNG`) and video clips (`MP4`) with visual scanning overlays and real-time step diagnostics.
- **Scientific Image Analytics**: Computes pixel-level properties including:
  - **Discrete Fourier Transform (DFT) Spectral Check**: Exposes high-frequency grid artifacts left by GAN generators.
  - **Laplacian Edge Blur Check**: Compares sharpness differences between facial regions and the background image to flag boundary blending.
  - **Compression Noise Variance**: Highlights texture inconsistencies and JPEG block grids.
- **Robust Model Fallback**: Features a framework-independent model loader supporting:
  - Custom Keras/TensorFlow Xception weights (if file is loaded).
  - Pretrained PyTorch torchvision models (as feature extraction checks).
  - Advanced analytical/heuristic metrics (runs out-of-the-box with standard NumPy and OpenCV).
- **Demo Gallery**: Includes 6 preloaded sample files (authentic camera captures, synthetic styleGAN models, and lip-sync swaps) with one-click AJAX analysis.
- **Premium Aesthetics**: Engineered with a dark slate glassmorphism design, glowing neon status indicators, and custom CSS scanning animations.

---

## 📂 Project Directory Structure

```
deepfake-detector/
├── app/                          # Main Flask application
│   ├── __init__.py               # Flask application factory
│   ├── routes.py                 # Views & REST API endpoints
│   ├── utils.py                  # Face cropping & frame extraction helpers
│   ├── model.py                  # Inference logic & mathematical analysis
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css         # Glassmorphism dark mode style sheet
│   │   ├── js/
│   │   │   └── script.js         # Upload events and AJAX handlers
│   │   ├── uploads/              # Temporary user uploads directory
│   │   └── samples/              # Copy of demo samples for frontend mapping
│   │       ├── images/
│   │       └── videos/
│   └── templates/
│       ├── base.html             # Master layout shell
│       ├── home.html             # Landing & Educational dashboard
│       ├── upload.html           # Interactive file drop zone
│       ├── results.html          # Detailed integrity report
│       └── demo.html             # Lab gallery grid
│
├── models/                       # Folder placeholder for DL weights
│
├── samples/                      # Root-level copies of lab media samples
│   ├── images/
│   └── videos/
│
├── tests/                        # Unit tests folder
│   └── test_app.py               # Flask routing & prediction tests
│
├── config.py                     # Configuration settings (size limits, folders)
├── requirements.txt              # Project dependency listing
├── run.py                        # Entry point to execute local server
└── README.md                     # This documentation
```

---

## 🛠️ Setup and Installation

### Prerequisites
- Python 3.9+ (Python 3.14 recommended/tested)
- Pip package manager

### 🚀 Quick Start (Windows)
For Windows users, you can use the automated single-click run script:
```powershell
./run.bat
```
*This script will set up the virtual environment, install dependencies, open the web browser, and start the local Flask server.*

---

### 🔧 Manual Setup (All Platforms)

#### 1. Initialize Workspace
Navigate to the project directory and create a virtual environment:
```bash
python -m venv venv
```

Activate the virtual environment:
- **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Windows (CMD):**
  ```cmd
  .\venv\Scripts\activate.bat
  ```
- **Linux/macOS:**
  ```bash
  source venv/bin/activate
  ```

#### 2. Install Dependencies
Install the required packages from `requirements.txt`:
```bash
pip install -r requirements.txt
```

#### 3. Run Automated Tests
Verify that the test suite compiles and passes:
```bash
pytest tests/test_app.py
```

#### 4. Start Flask Server
Run the entry point to initiate the development server:
```bash
python run.py
```

Open your browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 🔬 Scientific Algorithms Explained

### 1. DFT Spectral Anomaly Search
Generative Adversarial Networks (like StyleGAN) use upsampling convolutions that introduce periodic pixel artifacts. By transforming the image crop into the frequency domain using the **2D Discrete Fourier Transform (DFT)** and masking out low frequencies, we calculate the ratio of anomalous high-frequency spectrum spikes. If the ratio exceeds a threshold (typically > 0.4), it indicates generative origins.

### 2. Laplacian Sharpness Disparity
Spliced deepfakes often exhibit sharp edges on boundaries but soft, blurry pixels inside the facial region due to scaling and blending. We apply a **Laplacian filter** to calculate the variance of second-order gradients. By dividing the face blur variance by the full-image blur variance, we compute a sharpness ratio. Significant deviations from 1.0 flag composite splicing.

### 3. Compression Noise Variance
Deepfakes often lack high-frequency sensor noise (cameras introduce subtle sensor noise, whereas generative models smooth them out). We analyze the high-frequency residual of the image to measure compression blocks and local noise variance. Discrepancies point to mixed-source digital signatures.
