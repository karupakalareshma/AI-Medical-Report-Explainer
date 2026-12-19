
import streamlit as st
import pytesseract
from PIL import Image
from pypdf import PdfReader
import re

# Tesseract installation path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

st.set_page_config(
    page_title="AI Medical Report Explainer",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 AI Medical Report Explainer")

st.write(
    "Upload your medical report to extract and analyse "
    "your laboratory test results."
)

st.title("🩺 AI Medical Report Explainer")

st.write(
    "Upload your medical report to extract and analyse "
    "your laboratory test results."
)


# Identify CBC test names
TESTS = {
    "Hemoglobin": ["Hemoglobin"],
    "RBC Count": ["RBC Count", "RBC"],
    "WBC Count": ["WBC Count", "WBC"],
    "Platelets": ["Platelets"],
    "Hematocrit": ["Hematocrit", "HCT"],
    "MCV": ["MCV"],
    "MCH": ["MCH"],
    "MCHC": ["MCHC"]
}


# Analyse extracted text
def analyse_report(text):

    results = []

    for line in text.splitlines():

        for test_name, aliases in TESTS.items():

            matched = False

            for alias in sorted(aliases, key=len, reverse=True):
                match = re.search(
                    r"\b" + re.escape(alias) + r"\b",
                    line,
                    re.IGNORECASE
                )

                if match:
                    matched = True
                    break

            if not matched:
                continue

            # Extract numbers from the part after the test name
            remaining_text = line[match.end():]

            numbers = re.findall(
                r"\d[\d,]*(?:\.\d+)?",
                remaining_text
            )

            if len(numbers) < 3:
                continue

            try:
                value = float(numbers[0].replace(",", ""))
                lower = float(numbers[1].replace(",", ""))
                upper = float(numbers[2].replace(",", ""))

                if lower > upper:
                    continue

                if value < lower:
                    status = "Low"
                elif value > upper:
                    status = "High"
                else:
                    status = "Normal"

                results.append({
                    "Test": test_name,
                    "Result": value,
                    "Reference Range": f"{lower} - {upper}",
                    "Status": status
                })

            except ValueError:
                continue

            break

    return results


# Upload report
uploaded_file = st.file_uploader(
    "Upload your medical report",
    type=["png", "jpg", "jpeg", "pdf"]
)


if uploaded_file is not None:

    st.success("Report uploaded successfully!")

    extracted_text = ""

    # Image OCR
    if uploaded_file.type.startswith("image"):

        image = Image.open(uploaded_file)

        st.subheader("Uploaded Medical Report")
        st.image(image, use_container_width=True)

        with st.spinner("Extracting text from image..."):
            extracted_text = pytesseract.image_to_string(image)

    # PDF text extraction
    elif uploaded_file.type == "application/pdf":

        with st.spinner("Extracting text from PDF..."):

            pdf = PdfReader(uploaded_file)

            for page in pdf.pages:
                extracted_text += page.extract_text() or ""

    # Show extracted text
    st.subheader("Extracted Medical Report Text")

    st.text_area(
        "OCR Output",
        value=extracted_text,
        height=250
    )

    # Analyse report
    if st.button("Analyse Medical Report"):

        results = analyse_report(extracted_text)

        if results:

            st.subheader("Medical Test Analysis")

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Analysis Summary")

            low_count = sum(
                1 for item in results
                if item["Status"] == "Low"
            )

            high_count = sum(
                1 for item in results
                if item["Status"] == "High"
            )

            normal_count = sum(
                1 for item in results
                if item["Status"] == "Normal"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Normal", normal_count)
            col2.metric("Low", low_count)
            col3.metric("High", high_count)

            st.warning(
                "These labels only compare extracted values "
                "with the reference ranges read from the report. "
                "They are not medical diagnoses. Verify all values "
                "against the original report."
            )

        else:

            st.error(
                "Could not identify the test values. "
                "Please check the extracted text or upload "
                "a clearer report."
            )


st.caption(
    "AI Medical Report Explainer"
)
