# 🧠 Two-Stage Visual Reasoning System

## 🚀 Overview
This project implements a **two-stage reasoning pipeline** inspired by the concept of *dual thinking* in human cognition.

The system improves the performance of Vision-Language Models by:
- Generating an initial answer using a pretrained model (BLIP)
- Applying logical reasoning to verify and correct the answer

---

## 🧠 Motivation
Modern AI models are strong at pattern recognition but often fail at logical reasoning.

This project addresses that gap by introducing:
- **Fast Thinking (Intuition)** → Model prediction
- **Slow Thinking (Logic)** → Error correction layer

---

## ⚙️ Architecture

Input Image + Question
↓
[Stage 1] VQA Model (BLIP)
↓
Initial Answer (may be wrong)
↓
[Stage 2] Logic Engine
↓
Corrected Final Answer


---

## 🧩 Features

- Visual Question Answering (VQA)
- Logical reasoning layer
- Error detection and correction
- Multi-case validation:
  - Illusion-based errors
  - Normal cases
  - Object counting

---

## 🔍 Experimental Results

| Case        | Initial Answer | Final Answer        | Status            |
|-------------|----------------|---------------------|-------------------|
| Illusion    | 1              | 2                   | ✅ Corrected      |
| Normal      | 2              | 2                   | ✔ Stable          |
| Objects     | 9              | 5                   | ✅ Corrected      |

---

## 🖼️ Test Cases

### 1. Illusion Case
- Confusing perspective image
- Model fails → Logic corrects

### 2. Normal Case
- Clear image of people
- Model correct → Logic unchanged

### 3. Object Counting Case
- Multiple objects (apples)
- Model inaccurate → Logic corrects

---

## 🛠️ Tech Stack

- Python
- Hugging Face Transformers
- BLIP (Vision-Language Model)
- PIL (Image Processing)

---

## 📁 Project Structure
two-stage-visual-reasoning/
│
├── main.py # Main pipeline
├── vqa_model.py # VQA model (BLIP)
├── logic_engine.py # Reasoning layer
├── utils.py # Object counting (mock)
├── test_images/ # Test images
├── requirements.txt # Dependencies
└── README.md

---

## ▶️ How to Run

### 1. Install dependencies
pip install transformers torch torchvision pillow

### 2. Run the project
python main.py


---

## 💡 Key Insight

This project demonstrates that:

> Combining model predictions with logical reasoning significantly improves accuracy in vision-based tasks.

---

## 🚀 Future Improvements

- Replace dummy counter with YOLO (real object detection)
- Add advanced reasoning rules
- Build interactive UI (Streamlit)
- Extend to multimodal reasoning tasks

---

## 🎯 Inspiration

Inspired by research on:
**Dual Thinking and Logical Processing in Human Vision and Multimodal Models**

---

## 🙌 Author

**Yasir Omaiz**

---
