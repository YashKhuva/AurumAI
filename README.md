# 💎 **AurumAI** – Gold Design Identification System

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-brightgreen.svg)](https://fastapi.tiangolo.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-orange.svg)](https://pytorch.org/)

**AurumAI** is an AI-powered system that identifies gold jewellery designs (**rings**, **necklaces**, **bracelets**) using image similarity search. It leverages **ResNet50** deep feature extraction and **FAISS** vector search to match uploaded images against your design dataset in milliseconds.

> Upload → Extract → Search → **Match!**

---

## 🚀 **Features**

| Feature | Description |
|---------|-------------|
| 📸 **Image Upload** | Drag & drop or file upload interface |
| 🧠 **Deep Features** | **ResNet50** pretrained embeddings (2048-dim) |
| ⚡ **FAISS Search** | Sub-10ms similarity search on 10K+ designs |
| 🎯 **Top-K Results** | Configurable **K** with confidence scores |
| 🗂 **Category Filter** | **Ring**, **Necklace**, **Bracelet** search |
| 🌐 **Web UI** | Production-ready **FastAPI** + responsive HTML |
| 📊 **Batch Processing** | Index thousands of designs automatically |

---

## 🏗️ **System Architecture**

```mermaid
graph TD
    A[User Uploads Image] --> B[FastAPI Backend]
    B --> C[ResNet50 Embedding]
    C --> D[FAISS Vector Search]
    D --> E[Metadata Lookup JSON]
    E --> F[Top-K Results UI]
```

**Flow**: Image → **Preprocess** → **Extract 2048-dim embedding** → **FAISS kNN** → **Rank by cosine similarity** → **Display with scores**

---

# 📁 Project Structure

AurumAI/
│
├── **api/**
│   └── `routes.py`
│
├── **services/**
│   ├── `embedding_service.py`
│   └── `search_service.py`
│
├── **storage/**
│   ├── `faiss_manager.py`
│   └── `metadata_manager.py`
│
├── **model/**
│   └── `extractor.py`
│
├── **dataset/**
│   ├── `necklace/`
│   ├── `ring/`
│   └── `bracelet/`
│
├── **templates/**
│   └── `index.html`
│
├── **static/**
│   └── `style.css`
│
├── `build_index.py`
├── `main.py`
└── `requirements.txt`

---

## 🚀 **Quick Start**

### **1. Clone & Setup**

```bash
git clone https://github.com/HARDIKKUMAR-NANDANIYA/AurumAI.git
cd AurumAI
```

### **2. Environment**

```bash
# Create virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### **3. Prepare Dataset**

Place your jewellery images in `dataset/` following this structure:
dataset/
├── necklace/
│ ├── D001/ # Die ID folder
│ │ ├── img1.jpg
│ │ └── img2.jpg
│ └── D002/
├── ring/
└── bracelet/


### **4. Build FAISS Index**

```bash
python build_index.py
```

This creates:
- `faiss_index.bin` (vector index)
- `metadata.json` (die_id → image path mapping)

### **5. Run Application**

```bash
 pip install uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**Visit**: [http://localhost:8000](http://localhost:8000)

---

## 🎯 **Usage Example**

1. **Upload** any gold jewellery image
2. **Select category** (optional): Ring/Necklace/Bracelet
3. **View results**:

🔥 TOP MATCH
Die ID: D008 (98.7%)
📷 dataset/ring/D008/img1.jpg

📊 OTHER MATCHES
D001 → 89.2%
D012 → 78.5%
D045 → 72.1%


---

## 🧪 **Tech Stack**

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Backend** | **FastAPI** | REST API + Web UI |
| **Model** | **ResNet50** | Feature extraction |
| **Search** | **FAISS** | Vector similarity |
| **Processing** | **PyTorch**, **PIL**, **NumPy** | Image/model pipeline |
| **Frontend** | **Jinja2**, **HTML/CSS** | Responsive UI |
| **Server** | **Uvicorn** | ASGI server |

---

## 📈 **Performance**

| Dataset Size | Index Build | Query Time | RAM |
|--------------|-------------|------------|-----|
| **1K designs** | 12s | **2ms** | 128MB |
| **10K designs** | 1m20s | **3ms** | 512MB |
| **50K designs** | 6m | **5ms** | 2GB |

**Hardware**: CPU-only, no GPU required for inference.

---


## ⚠️ **Known Limitations**

- ✅ **Dataset quality** critical for accuracy
- ✅ **Lighting/angle** variations reduce matches
- ✅ **Single-angle** images work best
- ✅ **CPU-only** inference (GPU optional)

---

## 🔮 **Future Enhancements**

| Priority | Feature | Status |
|----------|---------|--------|
| **High** | Fine-tuned jewellery model | 🔄 Planned |
| **High** | Multi-angle recognition | 🔄 Planned |
| **Med** | Mobile app (React Native) | ⏳ Future |
| **Med** | Real-time camera scan | ⏳ Future |
| **Low** | Cloud deployment (AWS) | ⏳ Future |
| **Low** | Text search (design names) | ⏳ Future |

---


## 📞 **Contact**

**HARDIKKUMAR NANDANIYA**  
[LinkedIn](https://www.linkedin.com/in/hardik-nandaniya-7104b8236/) | [hardik.nandaniya@example.com](mailto:hardiknandaniya811@gmail.com)

**⭐ Star this repo if you found it useful!**

---

<div align="center">

**Built with ❤️ for gold jewellery designers**

</div>
