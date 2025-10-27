# 🖼️ AI Image Analyzer

A simple Python script to analyze images using a pretrained Vision Transformer (ViT) model and extract top tags for each image. The script works locally and does not require a GUI.

---

## 🚀 Features

- Uses `google/vit-base-patch16-224` from Hugging Face
- Processes all images in a `samples/` folder
- Outputs top 5 tags per image

---

## 📋 Requirements

- Python 3.12+
- PyTorch
- Transformers
- Pillow
- NumPy

---

## 📦 Installation

### 1️⃣ Clone the repository

Clone the repository or place your files locally.

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
```

### 3️⃣ Activate the virtual environment

**Windows (PowerShell):**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Create samples folder

Create a `samples/` folder and add images you want to analyze.

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

You will see output like:

```
image1.jpg: Top Tags -> cat, animal, pet, mammal, feline
image2.png: Top Tags -> dog, animal, pet, mammal, canine
```

---

## 📁 File Structure

```
ai-image-analyzer/
│
├── main.py              # Main script
├── requirements.txt     # Python dependencies
├── samples/             # Folder to put your images
└── README.md            # Project documentation
```

---

## 📦 requirements.txt

```
torch==2.4.1
transformers==4.45.2
Pillow==12.0.0
numpy==1.26.4
```

---

## ⚠️ Notes

- The first run will download the pretrained model from Hugging Face. Ensure an internet connection during this step.
- The `samples/` folder can contain any number of images in formats like `.jpg`, `.png`, etc.

---

## 📜 License

This project is open-source and free to use for educational or personal purposes.

**Model credit:** Hugging Face - [google/vit-base-patch16-224](https://huggingface.co/google/vit-base-patch16-224)

---

## 🧑💻 Author

**Momin Mohammed Arfat**  
Full Stack / Python Developer  
⭐ GitHub: [@mdarfatwork](https://github.com/mdarfatwork)