import streamlit as st

st.set_page_config(page_title="Caesar Cipher Tool", page_icon="🔐")

st.title("🔐 Caesar Cipher Encryptor & Decryptor")

text = st.text_area("Enter Text")
shift = st.slider("Select Shift Key", 1, 25, 3)

operation = st.radio(
    "Choose Operation",
    ["Encrypt", "Decrypt"]
)

def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "Decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char

    return result

if st.button("Process"):
    output = caesar_cipher(text, shift, operation)
    st.success("Result")
    st.code(output)