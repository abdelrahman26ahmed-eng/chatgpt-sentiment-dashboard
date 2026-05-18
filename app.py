import streamlit as st
from textblob import TextBlob

st.title("Sentiment Analysis on ChatGPT Reviews")

st.write("Enter a review and the model will predict if it is Positive or Negative.")

text = st.text_input("Write your review here:")

if st.button("Analyze Sentiment"):

    analysis = TextBlob(text)

    if analysis.sentiment.polarity > 0:
        st.success("Positive Review 😀")

    else:
        st.error("Negative Review 😠")
        