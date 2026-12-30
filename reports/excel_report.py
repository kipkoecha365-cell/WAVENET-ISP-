
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from backend.app.database.operations import fetch_all

EXPORT_DIR = Path("exports")
EXPORT_DIR.mkdir(exist_ok=True)

def export_customer_report():

    customers = fetch_all(
        """
        SELECT
            customer_code,
            full_name,
            email,
            phone,
            service_address,
            status,
            created_at
        FROM customers
        ORDER BY id
        """

    )

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Customers"

    headers = [
        "Customer Code",
        "Full Name,"
        "Email",
        "Phone",
        "Address",
        "Status",
        "Registration Date"



    ]

    sheet.append(headers)

    for cell in sheet[1]:
        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )

        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="123850"
        )

        cell.alignment = Alignment(
            horizontal="center"
        )

    for customer in customers:
        sheet.append([
            customer["customer_code"],
            customer["full_name"],
            customer["email"],
            customer["phone"],
            customer["service_address"],
            customer["status"],
            str(customer["created_at"])
        ])

    for column in sheet.columns:
        max_length = max(
            len(str(cell.value or ""))
            for cell in column
        )

        sheet.column_dimensions[
            get_column_letter(column[0].column)
        ].width = min(max_length + 3, 40)

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    file_path = EXPORT_DIR / "wavenet_customers.xlsx"

    workbook.save(file_path)

    return file_path