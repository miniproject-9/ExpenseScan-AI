# ExpenseScan AI – AI-Powered Receipt Scanner and Expense Tracker

## Project Overview
ExpenseScan AI is a Python-based application that uses Optical Character Recognition (OCR) to read receipt images and extract important expense information automatically.

## Problem Statement
Manually recording expenses from receipts can be time-consuming. This project aims to reduce that effort by automatically recognizing receipt text and extracting key details.

## Features
- Upload receipt images (JPG, JPEG, PNG).
- Extract text from receipts using EasyOCR.
- Identify merchant name.
- Extract receipt date.
- Detect total amount.
- Display complete OCR text for verification.

## Technologies Used
- Python
- EasyOCR
- Streamlit
- NumPy
- Pillow
- Regular Expressions (Regex)
- Google Colab
- Cloudflare Tunnel

## How It Works
1. The user uploads a receipt image.
2. The application processes the image.
3. EasyOCR recognizes the text in the receipt.
4. Python processes the recognized text to identify the merchant, date, and total amount.
5. The extracted information is displayed in the Streamlit interface.

## Installation and Usage

Install the required libraries:

```bash
pip install streamlit easyocr numpy pillow
```

Run the application:

```bash
streamlit run app.py
```

## Project Status
This project is an initial working prototype. The current version supports receipt image upload and basic extraction of important details.

## Future Improvements
- Improve accuracy across different receipt formats.
- Support more date and currency formats.
- Store and manage previous receipts.
- Generate expense summaries and reports.
- Export extracted data to CSV.

## Developer
Developed as an individual AI project for an internship assessment.
