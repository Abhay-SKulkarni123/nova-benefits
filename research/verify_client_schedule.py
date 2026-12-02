#!/usr/bin/env python3
"""Verify the extracted client schedule against the source PDF.

This script intentionally performs a second extraction from the PDF using
pypdf, then compares the result with research/client-schedule.csv. It does not
contain any capacity or simulation logic.
"""

from __future__ import annotations

import csv
import hashlib
import re
from datetime import date, datetime
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "research" / "client-schedule.csv"
PDF_CANDIDATES = [
    ROOT / "source" / "renewal-rush-45k-assignment.pdf",
    ROOT / "reference" / "Nova-Benefits.pdf",
]

EXPECTED_COLUMNS = [
    "client_id",
    "lives",
    "expected_data_date",
    "insurer",
]

DAY_INDEX = {
    "Mon": 0,
    "Tue": 1,
    "Wed": 2,
    "Thu": 3,
    "Fri": 4,
    "Sat": 5,
    "Sun": 6,
}
MONTH_INDEX = {"Feb": 2, "Mar": 3}


def fail(errors: list[str]) -> None:
    print("Result: FAIL")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)


def main() -> None:
    errors: list[str] = []

    pdf_path = next((path for path in PDF_CANDIDATES if path.exists()), None)
    if pdf_path is None:
        fail(
            [
                "Source PDF not found. Expected one of: "
                + ", ".join(str(path) for path in PDF_CANDIDATES)
            ]
        )

    pdf_bytes = pdf_path.read_bytes()
    pdf_hash = hashlib.sha256(pdf_bytes).hexdigest()
    reader = PdfReader(str(pdf_path))

    if len(reader.pages) != 8:
        errors.append(f"Expected 8 PDF pages, found {len(reader.pages)}.")

    pdf_text = "\n".join(
        (reader.pages[index].extract_text() or "") for index in (1, 2)
    )

    schedule_pattern = re.compile(
        r"^(Client [A-Z])\s+([\d,]+)\s+"
        r"((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+\d{1,2}\s+(?:Feb|Mar))\s+"
        r"(Insurer \d)\s*$",
        re.MULTILINE,
    )
    pdf_rows = schedule_pattern.findall(pdf_text)

    if len(pdf_rows) != 25:
        errors.append(
            f"Expected 25 schedule rows in the PDF, parsed {len(pdf_rows)}."
        )

    pdf_schedule: list[tuple[str, int, str, str]] = []
    seen_clients: set[str] = set()
    for client, lives_text, date_text, insurer in pdf_rows:
        lives = int(lives_text.replace(",", ""))
        day_name, day_text, month_text = date_text.split()
        parsed_date = date(2027, MONTH_INDEX[month_text], int(day_text))
        iso_date = parsed_date.isoformat()

        if parsed_date.weekday() != DAY_INDEX[day_name]:
            errors.append(
                f"PDF date/day mismatch for {client}: "
                f"{day_name} {date_text} resolves to "
                f"{list(DAY_INDEX)[parsed_date.weekday()]}."
            )

        if client in seen_clients:
            errors.append(f"Duplicate client in PDF extraction: {client}.")
        seen_clients.add(client)

        if parsed_date.weekday() == 6:
            errors.append(f"Sunday data date found in PDF for {client}.")

        pdf_schedule.append((client, lives, iso_date, insurer))

    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        csv_reader = csv.DictReader(handle)
        if csv_reader.fieldnames != EXPECTED_COLUMNS:
            errors.append(
                "CSV columns do not match expected four columns: "
                f"{csv_reader.fieldnames!r}."
            )
        csv_rows = list(csv_reader)

    if len(csv_rows) != 25:
        errors.append(f"Expected 25 CSV rows, found {len(csv_rows)}.")

    csv_schedule: list[tuple[str, int, str, str]] = []
    for line_number, row in enumerate(csv_rows, start=2):
        for column in EXPECTED_COLUMNS:
            if not (row.get(column) or "").strip():
                errors.append(
                    f"CSV line {line_number}: column {column!r} is empty."
                )

        try:
            lives = int(row["lives"])
            if lives <= 0:
                errors.append(
                    f"CSV line {line_number}: lives must be positive: {lives}."
                )
        except (TypeError, ValueError):
            errors.append(
                f"CSV line {line_number}: lives is not an integer: "
                f"{row.get('lives')!r}."
            )
            lives = -1

        try:
            parsed_date = datetime.strptime(
                row["expected_data_date"], "%Y-%m-%d"
            ).date()
            if parsed_date.isoformat() != row["expected_data_date"]:
                errors.append(
                    f"CSV line {line_number}: date is not canonical ISO "
                    f"(YYYY-MM-DD): {row['expected_data_date']!r}."
                )
        except (TypeError, ValueError):
            errors.append(
                f"CSV line {line_number}: invalid ISO date: "
                f"{row.get('expected_data_date')!r}."
            )

        if not re.fullmatch(r"Insurer [1-4]", row["insurer"]):
            errors.append(
                f"CSV line {line_number}: invalid insurer label: "
                f"{row.get('insurer')!r}."
            )

        csv_schedule.append(
            (
                row["client_id"],
                lives,
                row["expected_data_date"],
                row["insurer"],
            )
        )

    if len({row[0] for row in csv_schedule}) != len(csv_schedule):
        errors.append("CSV contains duplicate client identifiers.")

    if csv_schedule != pdf_schedule:
        errors.append(
            "CSV schedule does not match the PDF extraction in order, "
            "lives, dates, or insurers."
        )

    csv_total_lives = sum(row[1] for row in csv_schedule)
    pdf_total_lives = sum(row[1] for row in pdf_schedule)
    if csv_total_lives != 45000:
        errors.append(
            f"CSV total lives is {csv_total_lives:,}, expected 45,000."
        )
    if pdf_total_lives != 45000:
        errors.append(
            f"PDF schedule total is {pdf_total_lives:,}, expected 45,000."
        )

    total_line = re.search(r"^Total\s+([\d,]+)\s*$", pdf_text, re.MULTILINE)
    if total_line is None:
        errors.append("Could not find the PDF 'Total' line.")
    elif int(total_line.group(1).replace(",", "")) != 45000:
        errors.append(
            f"PDF 'Total' line is {total_line.group(1)}, expected 45,000."
        )

    print(f"Source PDF: {pdf_path}")
    print(f"PDF SHA-256: {pdf_hash}")
    print(f"PDF pages: {len(reader.pages)}")
    print(f"PDF schedule rows parsed: {len(pdf_schedule)}")
    print(f"PDF total lives: {pdf_total_lives:,}")
    print(f"CSV rows: {len(csv_schedule)}")
    print(f"CSV total lives: {csv_total_lives:,}")
    print(f"CSV matches PDF in order/lives/dates/insurers: {csv_schedule == pdf_schedule}")

    if errors:
        fail(errors)

    print("Result: PASS")


if __name__ == "__main__":
    main()
