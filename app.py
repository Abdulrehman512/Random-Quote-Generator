import streamlit as st
import requests
import random

st.set_page_config(page_title="Random Quote Generator", page_icon="💡", layout="centered")

st.title("💡 Random Quote Generator")

st.write("Click the button below to get an inspirational quote!")

def get_quote():
    # Using a free API
    try:
        response = requests.get("https://type.fit/api/quotes")
        if response.status_code == 200:
            quotes = response.json()
            return random.choice(quotes)
        else:
            return {"text": "Could not fetch quote.", "author": "System"}
    except:
        return {"text": "Error connecting to API.", "author": "System"}

if st.button("✨ Get Quote"):
    quote = get_quote()
    st.markdown(f"> *{quote['text']}*")
    st.write(f"— **{quote['author'] if quote['author'] else 'Unknown'}**")
