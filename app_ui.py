import io
import requests
import streamlit as st
from PIL import Image

try:
    import pytesseract
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False

# 👉 If needed, set the tesseract path manually on Windows:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

FASTAPI_URL = "http://127.0.0.1:8000/solve"

st.set_page_config(page_title="My LeetCode Style Bot", layout="wide")

st.title("🧠 My LeetCode Style C++ Bot")
st.markdown(
    "Ask any LeetCode-style question or upload an image of a problem. "
    "The bot will generate a solution in **your** C++ style, using your past solutions."
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("✍️ Enter question text")
    question_text = st.text_area(
        "Problem statement",
        height=200,
        placeholder="Paste a LeetCode problem description here..."
    )

with col2:
    st.subheader("🖼️ Or upload an image of the question")
    image_file = st.file_uploader(
        "Upload screenshot (PNG/JPG)",
        type=["png", "jpg", "jpeg"]
    )

use_image = st.checkbox("Use image (OCR) if provided", value=True)

st.markdown("---")
generate_btn = st.button("⚙️ Generate Solution")

output_area = st.empty()

def extract_text_from_image(file) -> str:
    if not TESSERACT_AVAILABLE:
        return "ERROR: pytesseract is not installed in this environment."

    try:
        img = Image.open(file)
        text = pytesseract.image_to_string(img)
        return text
    except Exception as e:
        return f"ERROR extracting text from image: {e}"


def call_backend(question: str) -> str:
    try:
        resp = requests.post(FASTAPI_URL, json={"question": question})
        if resp.status_code != 200:
            return f"Backend error {resp.status_code}: {resp.text}"
        data = resp.json()
        return data.get("solution", "No solution field in response.")
    except Exception as e:
        return f"Error calling backend: {e}"


if generate_btn:
    final_question = question_text.strip()

    # If we want to use the image and it's provided, OCR it
    if use_image and image_file is not None:
        st.info("Running OCR on the uploaded image...")
        ocr_text = extract_text_from_image(image_file)

        if ocr_text.startswith("ERROR"):
            st.error(ocr_text)
        else:
            if final_question:
                # combine text + OCR if both provided
                final_question = final_question + "\n\n(Extra text from image:)\n" + ocr_text
            else:
                final_question = ocr_text

    if not final_question:
        st.warning("Please enter a question or upload an image with readable text.")
    else:
        st.info("Contacting your LeetCode style backend...")
        solution = call_backend(final_question)

        st.subheader("💻 Generated C++ Solution (in your style)")
        # Show as code block for C++
        st.code(solution, language="cpp")
