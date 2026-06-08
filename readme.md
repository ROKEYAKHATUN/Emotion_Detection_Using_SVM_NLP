# Emotion Detection Using NLP and SVM

## Project Overview

This project focuses on **Emotion Detection from Text** using **Natural Language Processing (NLP)** and **Machine Learning** techniques. The objective is to classify textual data into different emotions such as **Joy, Sadness, Anger, Fear, Love, and Surprise**.

The project uses **TF-IDF Vectorization** for feature extraction and **Linear Support Vector Classifier (LinearSVC)** for classification. Hyperparameter tuning is performed using **GridSearchCV** to optimize model performance.

---

## Model Performance

| Metric                | Value        |
| --------------------- | ------------ |
| Model                 | LinearSVC    |
| Feature Extraction    | TF-IDF       |
| Hyperparameter Tuning | GridSearchCV |
| Accuracy              | **90.15%**   |

> Update the accuracy value with your final result if it differs.

---

## Project Results

### Emotion Distribution

![Emotion Distribution](images/emotion_distribution.png)

The chart above shows the distribution of emotion categories in the training dataset.

---

### Confusion Matrix

![Confusion Matrix](images/confusion_matrix.png)

The confusion matrix visualizes model performance across all emotion classes and helps identify misclassifications.

---

### Sample Predictions

![Sample Predictions](images/sample_predictions.png)

The model can successfully predict emotions from previously unseen text inputs.

---

## Problem Statement

Understanding emotions expressed in text is an important task in Natural Language Processing. Emotion detection can be used in:

* Social Media Monitoring
* Customer Feedback Analysis
* Chatbots and Virtual Assistants
* Mental Health Support Systems
* Product Review Analysis
* Sentiment Analysis Applications

The goal of this project is to build an accurate machine learning model capable of identifying emotions from text automatically.

---

## Dataset

The project uses an Emotion Classification Dataset containing text samples labeled with one of the following emotions:

* Joy
* Sadness
* Anger
* Fear
* Love
* Surprise

Dataset Files:

* `train.txt` – Training Dataset
* `test.txt` – Testing Dataset

---

## Project Workflow

### 1. Data Loading

* Load training and testing datasets.
* Inspect dataset structure.

### 2. Exploratory Data Analysis (EDA)

* Dataset information.
* Missing value analysis.
* Emotion distribution analysis.
* Data visualization.

### 3. Feature Engineering

* TF-IDF Vectorization.
* Stop-word removal.
* Unigram and Bigram generation.

### 4. Model Training

* Linear Support Vector Classifier (LinearSVC).
* Hyperparameter tuning using GridSearchCV.

### 5. Model Evaluation

* Accuracy Score.
* Classification Report.
* Confusion Matrix.

### 6. Prediction System

* Real-time emotion prediction function.
* Sample predictions on unseen text.

### 7. Model Persistence

* Save trained model using Joblib.
* Save TF-IDF vectorizer for future predictions.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Joblib

---

## Machine Learning Pipeline

```text
Text Input
     ↓
TF-IDF Vectorization
     ↓
LinearSVC
     ↓
Emotion Prediction
```

---

## Features

✅ Data Cleaning and Exploration

✅ Emotion Distribution Visualization

✅ TF-IDF Feature Extraction

✅ LinearSVC Classification

✅ Hyperparameter Tuning with GridSearchCV

✅ Classification Report

✅ Confusion Matrix Visualization

✅ Real-Time Emotion Prediction

✅ Model Saving and Loading

---

## Sample Prediction

Example Input:

```python
detect_emotion("I got promoted today and I am very happy")
```

Output:

```text
joy
```

---

## Project Structure

```text
Emotion_Detection_Using_SVM/
│
├── Emotion_Detection_Using_SVM.ipynb
├── README.md
├── requirements.txt
├── emotion_detector.pkl
├── tfidf_vectorizer.pkl
│
└── images/
    ├── emotion_distribution.png
    ├── confusion_matrix.png
    └── sample_predictions.png
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Emotion_Detection_Using_SVM.git
cd Emotion_Detection_Using_SVM
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the notebook:

```bash
jupyter notebook
```

---

## Business Applications

This project can be applied in:

* Customer Feedback Analysis
* Social Media Analytics
* Brand Reputation Monitoring
* Mental Health Support Systems
* Product Review Analysis
* Intelligent Chatbots

---

## Future Improvements

* Compare with Logistic Regression and Naive Bayes.
* Experiment with advanced NLP techniques.
* Build a Streamlit web application.
* Deploy the model to the cloud.
* Explore deep learning approaches such as LSTM and Transformers.

---

## Conclusion

This project demonstrates a complete NLP workflow for multi-class emotion classification. By combining TF-IDF feature extraction with LinearSVC and GridSearchCV, the model achieves strong performance and provides a practical solution for emotion detection from text.

---

## Author

**Rokeya Khatun**

Aspiring Data Scientist | Machine Learning Enthusiast | NLP Learner
