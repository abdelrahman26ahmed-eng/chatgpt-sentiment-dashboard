import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

# ---------------- TITLE ----------------

st.title("Sentiment Analysis on ChatGPT Reviews")

st.write(
    "This dashboard analyzes ChatGPT reviews and predicts whether the sentiment is Positive or Negative."
)

# ---------------- DATASET ----------------

data = {
    "Review": [
        "ChatGPT is amazing and helpful",
        "I love using ChatGPT",
        "The answers are confusing",
        "I hate inaccurate responses",
        "Very useful AI tool",
        "Bad experience sometimes"
    ],
    "Sentiment": [
        "Positive",
        "Positive",
        "Negative",
        "Negative",
        "Positive",
        "Negative"
    ]
}

df = pd.DataFrame(data)

# ---------------- SHOW DATA ----------------

st.subheader("Dataset Preview")

st.dataframe(df)

# ---------------- USER INPUT ----------------

st.subheader("Try Your Own Review")

user_input = st.text_input("Write a review about ChatGPT")

# ---------------- SENTIMENT ANALYSIS ----------------

if st.button("Analyze Sentiment"):

    analysis = TextBlob(user_input)

    score = analysis.sentiment.polarity

    st.write(f"Sentiment Score: {score}")

    if score > 0:
        st.success("Positive Review 😀")
    else:
        st.error("Negative Review 😠")

# ---------------- CHART ----------------

st.subheader("Sentiment Distribution")

positive_count = sum(df["Sentiment"] == "Positive")
negative_count = sum(df["Sentiment"] == "Negative")

labels = ["Positive", "Negative"]
values = [positive_count, negative_count]

fig, ax = plt.subplots()

ax.bar(labels, values)

ax.set_title("Positive vs Negative Reviews")

st.pyplot(fig)