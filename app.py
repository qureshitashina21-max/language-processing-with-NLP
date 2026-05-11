import streamlit as st
import pickle

# Load trained pipeline model
with open("language_detector.pkl", "rb") as f:
    model = pickle.load(f)

# Page settings
st.set_page_config(
    page_title="Language Detector",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f5f5f5;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #4285F4;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

.stTextArea textarea {
    font-size: 20px;
}

.result-box {
    background-color: white;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #ddd;
    margin-top: 20px;
}

.language {
    font-size: 35px;
    color: green;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    "<div class='title'>Language Detector</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Detect the language like Google Translate</div>",
    unsafe_allow_html=True
)

# Text Input
text = st.text_area(
    "Enter Text",
    height=200,
    placeholder="Type your text here..."
)

# Detect Button
if st.button("Detect Language"):

    if text.strip() != "":

        # Prediction
        prediction = model.predict([text])[0]

        # Show Result
        st.markdown(
            f"""
            <div class='result-box'>
                <div class='language'>
                    {prediction}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("Please enter some text")