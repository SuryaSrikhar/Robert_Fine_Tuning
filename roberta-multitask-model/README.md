# RoBERTa Multitask Model for Question Classification

This repository contains a hybrid architecture system for classifying technical interview questions. It uses a fine-tuned RoBERTa model to predict a question's **Intent**, **Difficulty**, and **Topic(s)** simultaneously, while utilizing a robust structural rule-based system as a fallback and calibration anchor.

## Features
- **3-in-1 Prediction:** Classifies questions into Intents (definition, explanation, comparison, procedure, reasoning), Difficulty (easy, medium, hard), and Topics (DSA, OOP, OS, CN, DBMS).
- **Hybrid Architecture:** Uses a fine-tuned RoBERTa model for probabilistic scoring, combined with a linguistic rule-based system that prevents LLM hallucinations and drift.
- **Graceful Fallback:** If the trained neural network models aren't available locally, the system seamlessly falls back to a deterministic rule-based heuristic.

---

## 🚀 Quick Start Guide

### 1. Installation

Clone the repository and install the required dependencies. It is recommended to use a Python virtual environment.

```bash
# Clone the repository
git clone <your-repo-url>
cd roberta-multitask-model

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Training the Models (Optional but Recommended)

By default, the heavy `.bin`/`.safetensors` model weights are **not** included in this repository to save space. If you run the system without training, it will successfully use the rule-based fallback system.

To generate the full neural network predictions, train the models locally on your machine. The models will learn from the `data/dataset.json` file.

Run the following commands from the root of the project:

```bash
# Train the Difficulty model (~3-5 mins)
python -m model.train_difficulty

# Train the Intent model (~3-5 mins)
python -m model.train_intent

# Train the Topic model (Multi-label) (~3-5 mins)
python -m model.train_topic
```

Once training is complete, the weights will be saved automatically in the `model/saved_models/` directory.

### 3. Running the Application

You can interactively test the model by running the main entry script:

```bash
python main.py
```

