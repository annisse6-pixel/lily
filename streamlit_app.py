"""Versi Streamlit: menampilkan video lily yang sudah dirender.
Streamlit Cloud tidak bisa menjalankan pygame (tidak ada layar/jendela),
jadi animasinya diputar sebagai video."""
import os
import streamlit as st

st.set_page_config(page_title="for u aul", layout="centered")
st.markdown(
    "<style>.stApp{background:#040203} h1{color:#ffd7e8;text-align:center}</style>",
    unsafe_allow_html=True,
)
st.title("for u aul")

video = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lily-for-u-aul.mp4")
if os.path.exists(video):
    with open(video, "rb") as f:
        st.video(f.read(), autoplay=True, loop=True, muted=True)
else:
    st.error("File lily-for-u-aul.mp4 belum ada di repo ini.")
