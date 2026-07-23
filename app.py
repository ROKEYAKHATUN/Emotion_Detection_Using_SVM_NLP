import streamlit as st
import joblib

# Load model and vectorizer
model = joblib.load("emotion_detector.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

st.set_page_config(page_title="Emotion Detection", page_icon="😊")

st.title("😊 Emotion Detection using Machine Learning")

st.write("Enter a sentence below and the model will predict the emotion.")

# User input
text = st.text_area("Enter your text")

if st.button("Predict Emotion"):

    if text.strip() == "":
        st.warning("Please enter some text.")
    else:

        # Transform input
        text_vector = vectorizer.transform([text])

        # Prediction
        prediction = model.predict(text_vector)[0]

        st.success(f"Predicted Emotion: **{prediction}**")
