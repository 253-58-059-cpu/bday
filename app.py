
import streamlit as st
import os
from PIL import Image

st.set_page_config(
    page_title="Birthday Surprise",
    page_icon="🎂",
    layout="wide"
)

# ------------------------------------------
# CUSTOM DESIGN
# ------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    font-style: italic;
}

.stApp {
    background: linear-gradient(135deg, #fff0f5, #ffe4ec, #fff7f0);
}

.main-title {
    text-align: center;
    color: #d63384;
    font-size: 42px;
    font-weight: 600;
    font-style: italic;
    margin-top: 20px;
}

.subtitle {
    text-align: center;
    color: #8e3563;
    font-size: 20px;
    font-style: italic;
}

.birthday-message {
    text-align: center;
    color: #e91e63;
    font-size: 42px;
    font-weight: 600;
    font-style: italic;
    padding: 25px 10px;
    background: rgba(255,255,255,0.75);
    border-radius: 20px;
    margin: 20px 0;
}

.question {
    text-align: center;
    color: #a52a65;
    font-size: 26px;
    font-style: italic;
    font-weight: 500;
}

.stButton > button {
    background-color: #e75480;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 12px 30px;
    font-style: italic;
    font-size: 17px;
}

.stButton > button:hover {
    background-color: #c2185b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------
# HEADER
# ------------------------------------------
st.markdown(
    '<div class="main-title">A Special Birthday Surprise 🎂</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Someone has a beautiful surprise waiting for you 💗</div>',
    unsafe_allow_html=True
)

st.write("")

# ------------------------------------------
# NAME QUESTION
# ------------------------------------------
st.markdown(
    '<div class="question">1) What is your name?</div>',
    unsafe_allow_html=True
)

choice = st.radio(
    "Choose your name:",
    ["A) Moyna", "B) Cutuputu"],
    index=None
)

# ------------------------------------------
# SHOW BIRTHDAY MESSAGE
# ------------------------------------------
if st.button("Submit 💖"):

    if choice is None:
        st.warning("Please choose your name first!")

    else:
        if choice == "A) Moyna":
            birthday_name = "Cutuputu"
        else:
            birthday_name = "Moyna"

        st.balloons()

        st.markdown(
            f'<div class="birthday-message">'
            f'🎉 Happy Birthday {birthday_name}! 🎉'
            f'</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="subtitle">'
            'Wishing you endless happiness, love and beautiful memories! 💕'
            '</div>',
            unsafe_allow_html=True
        )

        # ----------------------------------
        # DISPLAY PHOTOS
        # ----------------------------------
        photo_folder = "photos"

        if os.path.exists(photo_folder):
            photo_files = [
                f for f in os.listdir(photo_folder)
                if f.lower().endswith(
                    (".jpg", ".jpeg", ".png", ".webp")
                )
            ]

            if photo_files:
                st.markdown(
                    '<div class="question">Beautiful Memories 💗</div>',
                    unsafe_allow_html=True
                )

                columns = st.columns(2)

                for index, photo in enumerate(photo_files):
                    image_path = os.path.join(photo_folder, photo)

                    with columns[index % 2]:
                        st.image(
                            image_path,
                            use_container_width=True
                        )
            else:
                st.info("No photos found in the photos folder.")
