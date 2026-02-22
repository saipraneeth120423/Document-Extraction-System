import sys
import json
import pandas as pd
from ocr_engine import extract_text
from classifier import classify_document
from extractor import extract_invoice_fields, extract_packing_list_fields


def main(file_path):
    print("STEP 1: Starting program")
    print("Processing file:", file_path)

    print("STEP 2: Running OCR...")
    text = extract_text(file_path)
    print("STEP 3: OCR Completed")

    doc_type = classify_document(text)
    print("STEP 4: Document Type:", doc_type)

    if doc_type == "Invoice":
        data = extract_invoice_fields(text)
    elif doc_type == "Packing List":
        data = extract_packing_list_fields(text)
    else:
        print("Unknown document type")
        return

    print("STEP 5: Extracted Data:", data)

    with open("output/result.json", "w") as f:
        json.dump(data, f, indent=4)

    df = pd.DataFrame([data])
    df.to_excel("output/result.xlsx", index=False)

    print("STEP 6: Extraction completed. Output saved.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide file path.")
    else:
        main(sys.argv[1])