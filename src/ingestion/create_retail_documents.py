
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Project data directory
OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

documents = {
    "promotion_policy.pdf": [
        "RETAIL PROMOTION POLICY",
        "1. Standard discounts",
        "Products may have discounts between 5% and 25%.",
        "2. Promotional eligibility",
        "Promotional discounts apply only during the stated offer period.",
        "3. Discount combinations",
        "Multiple promotional discounts cannot be combined unless explicitly authorized.",
        "4. Product exclusions",
        "Certain clearance products may be excluded from promotions.",
        "5. Approval",
        "Special promotional exceptions require manager approval."
    ],

    "return_policy.pdf": [
        "RETAIL RETURN AND REFUND POLICY",
        "1. Standard return window",
        "Eligible products can be returned within 30 calendar days of purchase.",
        "2. Product condition",
        "Products must be unused and returned with original packaging.",
        "3. Damaged products",
        "Damaged products must be reported within 48 hours of delivery.",
        "4. Refund processing",
        "Approved refunds are processed within 5 to 7 business days.",
        "5. Promotional products",
        "Promotional products follow the same standard return policy unless the offer states otherwise."
    ],

    "merchandising_guidelines.pdf": [
        "MERCHANDISING GUIDELINES",
        "1. Product placement",
        "High-demand products should be placed in visible customer-facing locations.",
        "2. Shelf organization",
        "Products should be grouped by category and brand.",
        "3. Pricing labels",
        "Every displayed product must have a clearly visible price label.",
        "4. Promotional displays",
        "Promotional products must display valid offer information.",
        "5. Stock visibility",
        "Empty shelves should be reported to the inventory team."
    ],

    "inventory_procedures.pdf": [
        "RETAIL INVENTORY PROCEDURES",
        "1. Stock monitoring",
        "Store inventory should be reviewed daily.",
        "2. Replenishment",
        "Replenishment should be initiated when stock falls below the configured minimum threshold.",
        "3. Stock discrepancies",
        "Differences between physical and system inventory must be reported.",
        "4. Stockouts",
        "Out-of-stock products must be flagged for replenishment.",
        "5. Inventory reporting",
        "Store managers should review weekly inventory reports."
    ]
}


def create_pdf(filename, lines):
    file_path = OUTPUT_DIR / filename

    pdf = canvas.Canvas(str(file_path), pagesize=A4)
    width, height = A4

    y = height - 70

    for index, line in enumerate(lines):
        if y < 70:
            pdf.showPage()
            y = height - 70

        if index == 0:
            pdf.setFont("Helvetica-Bold", 16)
        else:
            pdf.setFont("Helvetica", 11)

        pdf.drawString(55, y, line)
        y -= 35

    pdf.save()
    print(f"Created: {file_path}")


for filename, lines in documents.items():
    create_pdf(filename, lines)

print("\nAll retail policy documents created successfully!")
