
import streamlit as st
import easyocr
import numpy as np
import re
from PIL import Image

st.set_page_config(page_title="ExpenseScan AI", page_icon="🧾")

st.title("🧾 ExpenseScan AI")
st.write("Upload your receipt and extract important details using AI.")

@st.cache_resource
def load_reader():
    return easyocr.Reader(['en'], gpu=False)

uploaded_file = st.file_uploader(
    "Upload your receipt",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Receipt", width=400)

    if st.button("Extract Receipt Details"):

        with st.spinner("Reading your receipt..."):

            reader = load_reader()

            results = reader.readtext(np.array(image), detail=0)

            receipt_text = " ".join(results)

            # Extract merchant
            merchant = "Not found"

            if len(results) >= 2:
                merchant = " ".join(results[:2])
                merchant = merchant.replace(
                    "SUPERMA RKET", "Supermarket"
                )

            # Extract date
            date_match = re.search(
                r'\d{2}-\d{2}-\d{4}',
                receipt_text
            )

            date = date_match.group() if date_match else "Not found"

            # Extract total amount
            total_amount = None

            for i, text in enumerate(results):

                if any(label in text.lower() for label in [
    "grand total",
    "gand total",
    "net total",
    "amount due",
    "total payable"
]):

                    if i + 1 < len(results):

                        amount = results[i + 1].replace(",", ".")

                        match = re.search(r'\d+\.\d{2}', amount)

                        if match:
                            total_amount = match.group()
                            break

            # Display extracted details
            st.subheader("📋 Extracted Receipt Details")

            st.write("**Merchant:**", merchant)
            st.write("**Date:**", date)

            if total_amount:
                st.metric("Total Amount", total_amount)
            else:
                st.warning("Total amount could not be detected.")

            with st.expander("View Complete OCR Text"):
                for text in results:
                    st.write(text)
