from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Our Wedding Notebook", layout="wide")
book = Path(__file__).with_name("Wedding-Flowers.html")
st.iframe(book, height=1120)
with st.expander("Prefer an offline copy?"):
    st.write("This is the blank book. To keep your entries, use Save a copy inside the book. If your browser restricts embedded downloads, open this blank file in your desktop browser before you begin.")
    st.download_button("Download blank book", book.read_bytes(), file_name=book.name, mime="text/html")
