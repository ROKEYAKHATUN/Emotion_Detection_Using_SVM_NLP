# 😊 Emotion Detection Using NLP, SVM and Streamlit

## 📌 Project Overview

This project focuses on **Emotion Detection from Text** using **Natural Language Processing (NLP)** and **Machine Learning** techniques. The model classifies user-provided text into one of six emotion categories:

- 😊 Joy
- 😢 Sadness
- 😠 Anger
- 😨 Fear
- ❤️ Love
- 😲 Surprise

The application uses **TF-IDF Vectorization** for feature extraction and a **Linear Support Vector Classifier (LinearSVC)** for classification. Hyperparameter tuning was performed using **GridSearchCV** to improve the model's performance. A user-friendly **Streamlit web application** was also developed for real-time emotion prediction.

---

## 🚀 Live Demo

🔗 **Streamlit App:**  
https://emotion-detection-using-svm-nlp.streamlit.app/

---

## 📸 Application Preview

![Emotion Detection Streamlit App](images/streamlit_app.png)

---

## 📊 Model Performance

| Metric                | Value        |
| --------------------- | ------------ |
| Model                 | LinearSVC    |
| Feature Extraction    | TF-IDF       |
| Hyperparameter Tuning | GridSearchCV |
| Accuracy              | **90.15%**   |

---

## 🎯 Features

- ✅ Text Emotion Classification
- ✅ TF-IDF Feature Extraction
- ✅ LinearSVC Classification
- ✅ Hyperparameter Optimization using GridSearchCV
- ✅ Interactive Streamlit Web Application
- ✅ Real-Time Emotion Prediction
- ✅ Model Persistence using Joblib
- ✅ Clean and User-Friendly Interface

---

## 🗂 Dataset

The project uses an **Emotion Classification Dataset** consisting of text samples labeled into six emotion classes.

### Emotion Categories

- Joy
- Sadness
- Anger
- Fear
- Love
- Surprise

### Dataset Files

- `train.txt`
- `test.txt`

---

## 🔄 Project Workflow

### 1. Data Loading

- Load training and testing datasets
- Inspect dataset structure

### 2. Exploratory Data Analysis (EDA)

- Dataset information
- Missing value analysis
- Emotion distribution visualization

### 3. Text Preprocessing

- Lowercase conversion
- Stopword removal
- Text cleaning

### 4. Feature Engineering

- TF-IDF Vectorization
- Unigram & Bigram generation

### 5. Model Training

- Linear Support Vector Classifier (LinearSVC)
- Hyperparameter tuning using GridSearchCV

### 6. Model Evaluation

- Accuracy Score
- Classification Report
- Confusion Matrix

### 7. Model Saving

- Save trained model using Joblib
- Save TF-IDF vectorizer

### 8. Streamlit Deployment

- Real-time emotion prediction through a web interface

---

## 🧠 Machine Learning Pipeline

```text
Input Text
      │
      ▼
Text Preprocessing
      │
      ▼
TF-IDF Vectorizer
      │
      ▼
LinearSVC
      │
      ▼
Predicted Emotion
```

---

## 💻 Streamlit Web Application

The project includes a **Streamlit web application** where users can:

- Enter any sentence
- Predict emotions instantly
- View predictions in a clean and interactive interface

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

---

## 📂 Project Structure

```text
Emotion_Detection_Using_SVM/
│
├── Emotion_Detection_Using_SVM.ipynb
├── app.py
├── emotion_detector.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
│
└── images/
    ├── emotion_distribution.png
    ├── confusion_matrix.png
    ├── sample_predictions.png
    └── streamlit_app.png
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Emotion_Detection_Using_SVM.git
```

### Navigate to the project directory

```bash
cd Emotion_Detection_Using_SVM
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit application

```bash
streamlit run app.py
```

---

## 💡 Sample Prediction

### Input

```text
I am feeling nervous.
```

### Output

```text
Fear
```

---

## 🌍 Business Applications

- Customer Feedback Analysis
- Social Media Monitoring
- Product Review Analysis
- Mental Health Support Systems
- Intelligent Chatbots
- Virtual Assistants
- Sentiment Analysis

---

## 🔮 Future Improvements

- Deploy using Docker
- Compare with Transformer-based models (BERT)
- Add probability/confidence score
- Support batch predictions
- Integrate speech-to-text emotion detection
- Improve UI with custom themes

---

## 👩‍💻 Author

**Mst. Rokeya Khatun**

Aspiring Data Scientist | Machine Learning Enthusiast | NLP Learner

- GitHub: https://github.com/ROKEYAKHATUN
- LinkedIn: https://www.linkedin.com/in/rokeya-sriti/

---
