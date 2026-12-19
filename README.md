
# 🩺 AI Medical Report Explainer

## 📌 Project Overview

AI Medical Report Explainer is a Python-based medical application designed to help users understand their medical laboratory reports in simple and clear language.

The application allows users to upload medical reports in image and PDF formats, extracts medical information using Optical Character Recognition (OCR), and analyses supported laboratory test results by comparing them with the reference ranges provided in the report.

The main objective is to simplify complex medical information, identify values outside the provided reference ranges, and make medical test results easier to understand.

## ✨ Features

- Upload medical reports in PDF, PNG, JPG and JPEG formats.
- Extract text from medical report images using Tesseract OCR.
- Extract text from text-based PDF reports.
- Identify supported Complete Blood Count (CBC) test results.
- Compare medical test values with their reference ranges.
- Classify test results as Normal, Low or High.
- Display extracted medical information.
- Present medical test analysis in a structured table.
- Display a summary of normal and abnormal values.
- Simple and interactive Streamlit interface.

## 🛠️ Technologies Used

The following technologies are currently implemented in the application:

- **Python 3.11.9** – Core programming language.
- **Streamlit** – Interactive web application development.
- **Tesseract OCR** – Extracting text from medical report images.
- **Pytesseract** – Python integration for OCR.
- **Pillow (PIL)** – Image processing.
- **PyPDF** – Extracting text from PDF documents.
- **Regular Expressions (Regex)** – Identifying medical test names and values.

## 📚 Additional Installed Libraries

The project requirements also include the following libraries for planned development and future features:

- Pandas
- NumPy
- Scikit-learn
- Requests
- Python-dotenv
- Python-docx
- OpenPyXL
- Google GenAI
- LangChain
- LangChain Community
- NLTK
- spaCy
- Transformers
- PyTorch

## 📂 Project Structure

```text
AI_Medical/
│
├── app.py
├── test_ocr.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── venv/
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11.9
- Visual Studio Code
- Tesseract OCR

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd AI_Medical
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### Step 6: Install Tesseract OCR

Tesseract OCR is a separate software application and must be installed independently.

Download it from:

https://github.com/UB-Mannheim/tesseract/wiki

After installation, configure the Tesseract executable path in the Python application if necessary:

```python
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 🚀 How to Use

1. Open the AI Medical Report Explainer application.
2. Upload a medical report in a supported format.
3. View the uploaded medical report.
4. Extract text from the uploaded report.
5. Click the **Analyse Medical Report** button.
6. View the identified medical test results.
7. Check the Normal, Low and High classifications.
8. Review the extracted information and verify it against the original report.

## 🧪 Supported Medical Tests

The current version supports the following Complete Blood Count (CBC) parameters:

- Hemoglobin (Hb)
- RBC Count
- WBC Count
- Platelets
- Hematocrit (HCT)
- MCV
- MCH
- MCHC

## 🔮 Future Enhancements

- Integrate Google Gemini AI for detailed medical report explanations.
- Support different types of medical laboratory reports.
- Improve OCR accuracy and medical data extraction.
- Implement OCR for scanned PDF reports.
- Add visual charts for medical test results.
- Generate downloadable medical report summaries.
- Provide simple explanations of medical terminology.
- Expand support for additional laboratory tests.
- Implement NLP and machine learning features for medical information processing.

## 🔒 Privacy and Data Security

- Protect confidential patient information.
- Avoid uploading real patient reports to public repositories.
- Store API keys securely using environment variables.
- Use synthetic or de-identified reports for software testing.
- Implement appropriate privacy and security safeguards before processing real patient records.

## ⚠️ Medical Disclaimer

AI Medical Report Explainer is designed to assist users in understanding medical laboratory reports by extracting information and comparing test results with the reference ranges provided in the reports.

The application does not provide medical diagnosis or replace professional medical advice, diagnosis or treatment.

Values outside the reference ranges do not necessarily indicate a medical condition. Extracted information should always be verified against the original medical report.

Users should consult qualified healthcare professionals for proper interpretation of medical reports and healthcare decisions.

## 👩‍💻 Author

**Project Name:** AI Medical Report Explainer

**Programming Language:** Python 3.11.9

**Project Domain:** Healthcare and Artificial Intelligence

**Application Framework:** Streamlit
