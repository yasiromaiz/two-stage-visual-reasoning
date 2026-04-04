# 🧠 Two-Stage Visual Reasoning System

## 🚀 Overview

This project presents a **two-stage visual reasoning pipeline** that combines **Vision-Language Models (VLMs)** with **object detection** and a **logic-based reasoning layer**.

The system addresses a key limitation of modern AI systems:

> Models can *see* and *predict*, but often fail to *reason* consistently.

---

## 🧠 Core Idea

The system is inspired by **dual-process theory**:

* ⚡ **Fast Thinking (System 1)** → Intuition (BLIP model prediction)
* 🧠 **Slow Thinking (System 2)** → Logical reasoning + verification

---

## ⚙️ System Architecture

```
Input Image + Question
        ↓
[Stage 1] Vision-Language Model (BLIP)
        ↓
Initial Answer (Natural Language)
        ↓
[Stage 2] Object Detection (YOLOv8)
        ↓
Detected Object Count + Confidence
        ↓
[Stage 3] Logic Engine (Reasoning Layer)
        ↓
Final Answer (Corrected / Verified)
```

---

## 🔍 Components

### 1️⃣ VQA Model (BLIP)

* Generates initial answers using vision + language understanding
* Strength: semantic reasoning
* Limitation: weak at precise counting (hallucinations)

---

### 2️⃣ Object Detection (YOLOv8)

* Detects objects and counts them
* Provides:

  * Object count
  * Confidence scores
* Strength: perception accuracy
* Limitation: misses or double-counts objects

---

### 3️⃣ Logic Engine (Key Contribution)

* Extracts numerical meaning from natural language answers
* Applies **consistency rules** between:

  * Model prediction
  * Detection output
* Uses **confidence-aware reasoning** instead of blind correction

---

## 🧠 Reasoning Strategy

Instead of blindly trusting one source:

* ✅ If both agree → accept
* ✅ Small mismatch → trust model
* ✅ High detection confidence → trust YOLO
* ✅ Low detection confidence → trust model

---

## 📊 Experimental Observations

| Scenario       | BLIP | YOLO | Final | Insight            |
| -------------- | ---- | ---- | ----- | ------------------ |
| Counting error | 5    | 4    | 4     | Logic corrects     |
| Illusion case  | 2    | 1    | 1     | Perception wins    |
| Agreement case | 3    | 3    | 3     | Stable             |
| YOLO noise     | 3    | 6    | 3     | Logic avoids error |

---

## 🧪 Test Cases

### 🔹 Object Counting

* Cars, fruits, multiple objects
* Evaluates numerical consistency

### 🔹 Illusion-Based Images

* Ambiguous visual scenes
* Tests reasoning under confusion

### 🔹 Real-world Scenes

* Mixed complexity images
* Evaluates robustness

---

## 🛠️ Tech Stack

* **Python**
* **PyTorch**
* **Transformers (Hugging Face)**
* **BLIP (Salesforce)**
* **Ultralytics YOLOv8**
* **PIL / OpenCV**

---

## 📁 Project Structure

```
two-stage-visual-reasoning/
│
├── main.py                  # Main pipeline
├── vqa_model.py             # BLIP-based VQA
├── logic_engine.py          # Reasoning layer
├── utils.py                 # YOLO detection functions
├── dataset_loader.py        # Image + question loader
├── question_parser.py       # Extract target objects
├── evaluator.py             # Evaluation logic
│
├── test_images/             # Dataset (cars, illusions, counting)
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ▶️ How to Run

### 1. Clone Repository

```
git clone https://github.com/yasiromaiz/two-stage-visual-reasoning.git
cd two-stage-visual-reasoning
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run the System

```
python main.py
```

---

## ⚠️ Important Notes

* YOLO model weights (`yolov8n.pt`) are **not included**
* They will be downloaded automatically on first run
* Ensure stable internet connection

---

## 💡 Key Insights

* Vision-language models alone are **not reliable for counting tasks**
* Object detectors alone are **not fully accurate**
* Combining both with reasoning **improves robustness**
* Blind fusion is harmful — **confidence-aware reasoning is essential**

---

## 🚀 Future Work

* Replace rule-based logic with **learned fusion models**
* Integrate **confidence calibration**
* Use **benchmark datasets (VQA v2, CLEVR)**
* Add **quantitative evaluation metrics**
* Deploy using **Streamlit / Web Interface**

---

## 🎯 Research Perspective

This project explores:

> How structured reasoning can enhance multimodal AI systems beyond pure deep learning models.

---

## 👤 Author

**Yasir Omaiz**
CSE Undergraduate | Interested in Computer Vision & Multimodal AI

---

## ⭐ Final Note

This is not just a project — it is an **exploration of hybrid intelligence**, combining:

* Perception
* Language
* Reasoning

---
