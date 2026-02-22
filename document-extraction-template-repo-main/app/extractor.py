import re
# INVOICE EXTRACTION
def extract_invoice_fields(text):
    data = {}
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # VENDOR NAME 
    vendor_name = "Not Found"

    for line in lines[:10]:
        clean = line.strip()

        if any(word in clean.lower() for word in [
            "invoice", "tax invoice", "gstin", "date", "bill to", "ship to"
        ]):
            continue

        if re.search(r"(pvt|ltd|limited|corp|cargo|logistics|freight|private)", clean.lower()):
            vendor_name = clean
            break

        if clean.isupper() and len(clean) > 5:
            vendor_name = clean
            break

    data["Vendor Name"] = vendor_name

    # INVOICE NUMBER 
    invoice_number = "Not Found"

    invoice_patterns = [
        r"Invoice\s*No\.?[:\s]*([A-Za-z0-9\/\-]+)",
        r"Invoice\s*Number[:\s]*([A-Za-z0-9\/\-]+)",
        r"(INV[-]?\d+)"
    ]

    for pattern in invoice_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            invoice_number = match.group(1)
            break

    if invoice_number != "Not Found":
        invoice_number = invoice_number.replace(" ", "")

    if len(invoice_number) <= 1:
        full_match = re.search(r"[A-Za-z]+\/[A-Za-z0-9\/\-]+", text)
        if full_match:
            invoice_number = full_match.group()

    data["Invoice Number"] = invoice_number

    # INVOICE DATE
    invoice_date = "Not Found"

    date_patterns = [
        r"Invoice\s*Date[:\-\s]*([\d\-\/\.]+)",
        r"Date[:\-\s]*([\d\-\/\.]+)",
        r"(\d{4}-\d{2}-\d{2})",
        r"(\d{2}[/-]\d{2}[/-]\d{4})",
        r"(\d{2}[-/][A-Za-z]{3}[-/]\d{4})"
    ]

    for pattern in date_patterns:
        match = re.search(pattern, text)
        if match:
            invoice_date = match.group(1)
            break

    data["Invoice Date"] = invoice_date

    # LINE ITEMS 
    line_items = []

    for line in lines:
        match = re.search(
            r"([A-Za-z&\-\s]+)\s+(\d{4,6})?\s*(\d+)\s+(\d+)\s+(\d+)",
            line
        )

        if match:
            description = match.group(1).strip()
            quantity = match.group(3)
            rate = match.group(4)
            amount = match.group(5)

            if len(description) > 2:
                item = {
                    "Description": description,
                    "Quantity": quantity,
                    "Rate": rate,
                    "Amount": amount
                }
                line_items.append(item)

    data["Line Items"] = line_items

    return data

# PACKING LIST EXTRACTION
def extract_packing_list_fields(text):
    data = {}
    lines = text.split("\n")

    # PO / Order Number
    po_patterns = [
        r"Order\s*Number[:\-\s]*([A-Za-z0-9\-\/]+)",
        r"ORD-\d{4}-\d+",
        r"PO[:\-\s]*([A-Za-z0-9\-\/]+)"
    ]

    po_number = "Not Found"
    for pattern in po_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            po_number = match.group(1) if match.groups() else match.group()
            break

    data["PO Number"] = po_number

    # Ship To Address
    ship_to = "Not Found"
    for i, line in enumerate(lines):
        if "ship to" in line.lower():
            # take next 2 lines also (address usually multi-line)
            ship_to = " ".join(lines[i:i+3]).replace("Ship To:", "").strip()
            break

    data["Ship To Address"] = ship_to

    # TABLE EXTRACTION (FIXED)
    line_items = []

    for line in lines:

        match = re.search(
            r"^\s*(\d+)\s+"                  # Item No
            r"(\d{2}[-/]\d{2}[-/]\d{4})\s+"  # Date
            r"(ORD[-]?\d{4}[-]?\d+)\s+"      # Order No
            r"([A-Za-z0-9\-]+)\s+"           # Description
            r"([\d\/]+)\s+"                  # Dimensions
            r"([\d\.]+)\s+"                  # Net Kg
            r"([\d\.]+)",                    # CBM
            line
        )

        if match:
            item = {
                "Item No": match.group(1),
                "Date": match.group(2),
                "Order No": match.group(3),
                "Description": match.group(4),
                "Dimensions": match.group(5),
                "Net Kg": match.group(6),
                "CBM": match.group(7)
            }
            line_items.append(item)

    data["Line Items"] = line_items

    return data