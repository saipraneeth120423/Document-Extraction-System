import re

def classify_document(text):

    text = text.lower()

    # Strong Invoice signals
    invoice_patterns = [
        r"tax\s*invoice",
        r"invoice\s*no",
        r"invoice\s*number",
        r"invoice\s*date",
        r"gstin",
        r"bill\s*to"
    ]

    # Strong Packing List signals
    packing_patterns = [
        r"packing\s*list",
        r"ship\s*to",
        r"po\s*number",
        r"purchase\s*order",
        r"consignee",
        r"shipment"
    ]

    invoice_score = 0
    packing_score = 0

    # Count invoice signals
    for pattern in invoice_patterns:
        if re.search(pattern, text):
            invoice_score += 1

    # Count packing list signals
    for pattern in packing_patterns:
        if re.search(pattern, text):
            packing_score += 1

    # Decision logic
    if invoice_score >= 2 and invoice_score > packing_score:
        return "Invoice"

    elif packing_score >= 2 and packing_score > invoice_score:
        return "Packing List"

    elif invoice_score > 0 and packing_score == 0:
        return "Invoice"

    elif packing_score > 0 and invoice_score == 0:
        return "Packing List"

    else:
        return "Unknown"