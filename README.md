
# ⚡ Sarcasm Detection AI

A neural network-powered web application utilizing a Fine-Tuned BERT architecture to detect semantic irony and sarcasm in news headlines.

## 🧠 Core Architecture
This engine uses **Bidirectional Encoder Representations from Transformers (BERT)** to read sequence contexts simultaneously, detecting hidden contradictions that traditional keyword-based models (like Naive Bayes) miss. Output logits are mapped through a PyTorch Softmax classification layer to provide a real-time Confidence Matrix.

LIVE DEMO:[https://huggingface.co/spaces/DinoRex01/Sarcasm-Detector]

## 🚀 Installation & Execution

**1. Clone the repository**
```bash
git clone [https://github.com/YOUR_USERNAME/sarcasm-detection-ai.git](https://github.com/YOUR_USERNAME/sarcasm-detection-ai.git)
cd sarcasm-detection-ai
```
2. Install Dependencies
```Bash

pip install -r requirements.txt
```

3. Model Setup (Crucial)
Note: Due to GitHub file size limits, the pre-trained BERT model weights are not included in this repository.

    Train or download a fine-tuned BERT sequence classification model.

    Create a folder named sarcasm_model/ in the root directory.

    Place your model files (config.json, pytorch_model.bin, vocab.txt, etc.) inside this folder.

4. Launch the Application
Bash

python web_app.py

Access the dashboard via your local host browser at http://127.0.0.1:7860.
