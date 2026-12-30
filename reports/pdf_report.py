
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


from backend.app.database.operations import fetch_all

EXPORT_DIR = Path("exports")
EXPORT_DIR.mkdir(exist_ok=True)

def export_customer_pdf():

    customers = fetch_all(
        """
        SELECT
            customer_code,
            full_name,
            phone,
            status,
        FROM customers
        ORDER BY id
        """
    )
    file_path = EXPORT_DIR / "wavenet_customers.pdf"

    document = SimpleDocTemplate(
        str(file_path),
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "WAVENET CUSTOMER REPORT",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )
    data = [
        [
            "Customer_Code",
            "Customer_Name",
            "Phone",
            "status"
        ]
    ]

    for customer in customers:
        data.append([
            customer["customer_code"],
            customer["full_name"],
            customer["phone"],
            customer["status"]
        ])

        table = Table(
            data,
            repeatRows=1
        )

        table.setStyle(
            TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#123B50")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "PADDING",
                (0, 0),
                (-1, -1),
                8
            )
        ])

    
    )

    content.append(table)

    document.build(content)

    return file_path