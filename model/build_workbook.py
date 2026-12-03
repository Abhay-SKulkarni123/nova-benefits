from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import column_index_from_string, get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from .model_engine import BASE_CLIENTS, MODEL_START, Params, run_model
from .scenario_search import with_template

OUT = Path(__file__).resolve().parent / "nova-renewal-capacity-model.xlsx"

NAVY = "1F3864"
BLUE = "2F5597"
LIGHT_BLUE = "D9E2F3"
YELLOW = "FFF2CC"
GREY = "E7E6E6"
GREEN = "C6EFCE"
RED = "FFC7CE"
AMBER = "FFEB9C"
WHITE = "FFFFFF"
DARK_GREEN = "006100"
DARK_RED = "9C0006"

THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

INPUT_FILL = PatternFill("solid", fgColor=YELLOW)
CALC_FILL = PatternFill("solid", fgColor=GREY)
HEADER_FILL = PatternFill("solid", fgColor=NAVY)
SECTION_FILL = PatternFill("solid", fgColor=LIGHT_BLUE)
PASS_FILL = PatternFill("solid", fgColor=GREEN)
FAIL_FILL = PatternFill("solid", fgColor=RED)
WARN_FILL = PatternFill("solid", fgColor=AMBER)

HEADER_FONT = Font(bold=True, color=WHITE, size=10)
TITLE_FONT = Font(bold=True, size=15, color=WHITE)
SECTION_FONT = Font(bold=True, color=NAVY, size=10)
BODY_FONT = Font(size=10)
SMALL_FONT = Font(size=9)
NOTE_FONT = Font(size=9, italic=True, color="595959")

DAILY_FIRST = 5
DAILY_LAST = 50
LEDGER_FIRST = 5
LEDGER_ORIGINAL_ROWS = len(BASE_CLIENTS)
LEDGER_CORRECTION_ROWS = 46 * 4
LEDGER_LAST = LEDGER_FIRST + LEDGER_ORIGINAL_ROWS + LEDGER_CORRECTION_ROWS - 1
LEDGER_DAY_COLS = {di: get_column_letter(10 + di) for di in range(1, 47)}
LEDGER_TOTAL_COL = get_column_letter(10 + 47)
LEDGER_TOTAL_INDEX = column_index_from_string(LEDGER_TOTAL_COL)


def style_title(ws, text, end_col):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=end_col)
    c = ws.cell(row=1, column=1, value=text)
    c.font = TITLE_FONT
    c.fill = HEADER_FILL
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 26


def style_header(ws, row, headers):
    for j, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=j, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[row].height = 34


def style_body(c, fmt=None, wrap=False):
    c.border = BORDER
    c.font = BODY_FONT
    c.alignment = Alignment(vertical="top" if wrap else "center", wrap_text=wrap)
    if fmt:
        c.number_format = fmt


def build_inputs(wb):
    ws = wb.create_sheet("Inputs")
    style_title(ws, "Nova Benefits Renewal Rush 45K - Capacity Model Inputs", 5)
    ws.merge_cells("A2:E2")
    c = ws["A2"]
    c.value = (
        "Yellow cells are editable assumptions. Grey cells are calculated. "
        "Change the levers here and the Client Schedule, Daily Model, Results and Checks recalculate. "
        "The saved scenario table on Results is a run log, not the live model."
    )
    c.font = NOTE_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[2].height = 42

    style_header(ws, 4, ["Category", "Input / calculated field", "Value", "Unit", "Notes"])

    specs = [
        ("section", "Calendar and deadline"),
        ("model_start", "Model start", date(2027, 2, 15), "date", "First daily row.", "input"),
        ("model_end", "Model end", date(2027, 4, 1), "date", "Last daily row.", "input"),
        ("total_lives", "Total covered lives", 45000, "lives", "Control total. Client lives must sum to this.", "input"),
        ("client_count", "Number of corporate clients", 25, "clients", "Control total. The Client Schedule should contain 25 rows.", "input"),
        ("ecard_deadline", "E-card business deadline", date(2027, 4, 1), "date", "Policies start on this date.", "input"),
        ("deadline_mode", "Deadline interpretation", "Base - e-card by 31 Mar", "text", "Base U3. Alternative allows an e-card generated on 1 Apr.", "input"),
        ("ecard_cutoff", "E-card cutoff used by model", None, "date", "Base = 31 Mar; alternative = 1 Apr.", "calc"),
        ("last_safe_upload", "Last safe upload date (approved input)", date(2027, 3, 26), "date", "U3 base. Diagnostic input; should match the calculated date.", "input"),
        ("last_safe_upload_calc", "Calculated last safe upload", None, "date", "Cutoff minus insurer endorsement and e-card delays.", "calc"),
        ("email_receipt", "Assignment email receipt timestamp", None, "datetime", "Manual administrative input; not used in the capacity model.", "input"),

        ("section", "Nova operations"),
        ("permanent_count", "Permanent associates", 6, "people", "Current team.", "input"),
        ("permanent_rate", "Permanent productivity", 300, "records/person/working day", "Before automation.", "input"),
        ("working_days", "Working days", "Monday-Saturday; Sunday off", "text", "Sunday operational capacity is zero.", "input"),
        ("fifo_note", "Queue policy", "FIFO; corrections first on same-day tie", "text", "Oldest ready work first. Same-day tie-break is documented.", "input"),

        ("section", "Data quality and rework"),
        ("error_rate", "Incoming error rate", 0.15, "% of records", "Applies to records without a valid HR template.", "input"),
        ("catch_rate", "Nova validation catch rate", 0.80, "% of errors", "Caught errors return to HR; missed errors upload and are rejected.", "input"),
        ("template_error_rate", "HR template error rate", 0.06, "% of records", "Applies only to eligible template clients.", "input"),
        ("correction_days", "HR correction turnaround", 3, "calendar days", "Caught errors and rejected records return after this delay.", "input"),
        ("re_error_enabled", "Re-error sensitivity", "No", "Yes/No", "Base U11 is a clean correction. Turn on for sensitivity only.", "input"),
        ("max_correction_loops", "Maximum correction loops", 1, "loops", "Base 1. Sensitivity can use 2; the workbook caps at 2.", "input"),

        ("section", "Insurer turnaround"),
        ("endorsement_days", "Upload to endorsement", 4, "calendar days", "Calendar days, including Sundays.", "input"),
        ("ecard_days", "Endorsement to e-card", 1, "calendar day", "Calendar days, including Sundays.", "input"),

        ("section", "HR validation template"),
        ("template_limit", "Maximum template clients", 5, "clients", "KAM bandwidth constraint.", "input"),
        ("template_lead_days", "Template lead time", 7, "days", "At least this many days before the client data date.", "input"),
        ("template_lead_basis", "Template lead-time basis", "Calendar", "Calendar/Working", "Base U6 is calendar days. Working days is a sensitivity.", "input"),

        ("section", "Contract associates"),
        ("contractor_limit", "Contractor limit", 10, "people", "Maximum ten contractors.", "input"),
        ("contractor_count", "Contractor headcount", 8, "people", "Active scenario. Set to 0 for baseline.", "input"),
        ("contractor_decision_date", "Contractor hiring decision date", date(2027, 3, 6), "date", "Recommended plan decision date.", "input"),
        ("contractor_delay_days", "Decision-to-productivity delay", 5, "calendar days", "Contractors become productive five calendar days after the decision.", "input"),
        ("contractor_ramp_days", "Contractor ramp period", 6, "working days", "First six productive working days.", "input"),
        ("contractor_ramp_pct", "Contractor ramp productivity", 0.50, "% of full rate", "50% during ramp.", "input"),
        ("contractor_full_rate", "Contractor full productivity before automation", 300, "records/person/day", "U4 base.", "input"),
        ("contractor_cost_per_day", "Contractor daily cost", 1800, "INR/person/working day", "Paid from first productive day.", "input"),
        ("contractor_cost_end", "Contractor cost end date", date(2027, 3, 31), "date", "Inclusive. 30 Mar is a sensitivity.", "input"),
        ("contractor_first_productive", "Calculated first productive day", None, "date", "First working day on/after decision + delay.", "calc"),

        ("section", "Bulk validation automation"),
        ("automation_enabled", "Automation requested", "Yes", "Yes/No", "Active scenario. Set to No for baseline.", "input"),
        ("automation_request_date", "Automation request date", date(2027, 2, 15), "date", "Can be requested on any day.", "input"),
        ("automation_build_days", "Automation build duration", 10, "working days", "Monday-Saturday, skipping Sundays.", "input"),
        ("automation_rate", "Automation productivity", 450, "records/person/day", "All associates once live.", "input"),
        ("automation_absolute_450", "Absolute 450 during contractor ramp", "No", "Yes/No", "Sensitivity alternative, not base U5.", "input"),
        ("automation_build_start", "Calculated build start", None, "date", "U7: later of request date and 1 Mar.", "calc"),
        ("automation_day1", "Calculated build day 1", None, "date", "First working day on/after build start.", "calc"),
        ("automation_day10", "Calculated build day 10", None, "date", "Ten working days, skipping Sundays.", "calc"),
        ("automation_go_live", "Calculated automation go-live", None, "date", "Next working day after day 10.", "calc"),

        ("section", "Reporting and scenario label"),
        ("scenario_label", "Active scenario label", "Combined recommended", "text", "Label only. Edit lever inputs to change the live scenario.", "input"),
        ("display_decimals", "Display decimals for lives", 0, "places", "Internal calculations remain unrounded.", "input"),
    ]

    IN = {}
    row = 5
    for spec in specs:
        if spec[0] == "section":
            row += 1
            continue
        IN[spec[0]] = row
        row += 1

    category = ""
    for spec in specs:
        if spec[0] == "section":
            category = spec[1]
            r = row
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
            c = ws.cell(row=r, column=1, value=spec[1])
            c.fill = SECTION_FILL
            c.font = SECTION_FONT
            c.border = BORDER
            c.alignment = Alignment(vertical="center")
            row += 1
            continue
        key, label, value, unit, notes, kind = spec
        r = IN[key]
        ws.cell(row=r, column=1, value=category)
        ws.cell(row=r, column=2, value=label)
        c = ws.cell(row=r, column=3)
        if key == "ecard_cutoff":
            c.value = (
                f'=IF($C${IN["deadline_mode"]}="Base - e-card by 31 Mar",'
                f'$C${IN["ecard_deadline"]}-1,$C${IN["ecard_deadline"]})'
            )
        elif key == "last_safe_upload_calc":
            c.value = (
                f'=$C${IN["ecard_cutoff"]}-$C${IN["endorsement_days"]}'
                f'-$C${IN["ecard_days"]}'
            )
        elif key == "contractor_first_productive":
            c.value = (
                f'=IF(OR($C${IN["contractor_count"]}=0,$C${IN["contractor_decision_date"]}=""),"",'
                f'IF(WEEKDAY($C${IN["contractor_decision_date"]}+$C${IN["contractor_delay_days"]},2)=7,'
                f'$C${IN["contractor_decision_date"]}+$C${IN["contractor_delay_days"]}+1,'
                f'$C${IN["contractor_decision_date"]}+$C${IN["contractor_delay_days"]}))'
            )
        elif key == "automation_build_start":
            c.value = (
                f'=IF($C${IN["automation_enabled"]}="Yes",'
                f'MAX($C${IN["automation_request_date"]},DATE(2027,3,1)),"")'
            )
        elif key == "automation_day1":
            c.value = (
                f'=IF($C${IN["automation_enabled"]}="Yes",'
                f'WORKDAY.INTL($C${IN["automation_build_start"]}-1,1,11),"")'
            )
        elif key == "automation_day10":
            c.value = (
                f'=IF($C${IN["automation_enabled"]}="Yes",'
                f'WORKDAY.INTL($C${IN["automation_day1"]},$C${IN["automation_build_days"]}-1,11),"")'
            )
        elif key == "automation_go_live":
            c.value = (
                f'=IF($C${IN["automation_enabled"]}="Yes",'
                f'WORKDAY.INTL($C${IN["automation_day10"]},1,11),"")'
            )
        else:
            c.value = value
        ws.cell(row=r, column=4, value=unit)
        ws.cell(row=r, column=5, value=notes)
        for col in range(1, 6):
            cell = ws.cell(row=r, column=col)
            style_body(cell, wrap=(col == 5))
        c.fill = INPUT_FILL if kind == "input" else CALC_FILL
        if key in {
            "model_start", "model_end", "ecard_deadline", "ecard_cutoff",
            "last_safe_upload", "last_safe_upload_calc", "contractor_decision_date",
            "contractor_first_productive", "contractor_cost_end", "automation_request_date",
            "automation_build_start", "automation_day1", "automation_day10", "automation_go_live",
        }:
            c.number_format = "yyyy-mm-dd"
        elif key == "email_receipt":
            c.number_format = "yyyy-mm-dd hh:mm"
        elif key in {"error_rate", "catch_rate", "template_error_rate", "contractor_ramp_pct"}:
            c.number_format = "0%"
        elif key in {
            "permanent_rate", "automation_rate", "contractor_full_rate", "contractor_cost_per_day",
            "total_lives", "client_count", "permanent_count", "contractor_limit", "contractor_count",
            "contractor_ramp_days", "correction_days", "endorsement_days", "ecard_days",
            "template_limit", "template_lead_days", "automation_build_days", "max_correction_loops",
            "display_decimals", "contractor_delay_days",
        }:
            c.number_format = "#,##0"
        row += 1

    for key, options in {
        "deadline_mode": '"Base - e-card by 31 Mar,Alternative - e-card on 1 Apr"',
        "re_error_enabled": '"Yes,No"',
        "automation_enabled": '"Yes,No"',
        "automation_absolute_450": '"Yes,No"',
        "template_lead_basis": '"Calendar,Working"',
    }.items():
        dv = DataValidation(type="list", formula1=options, allow_blank=False)
        ws.add_data_validation(dv)
        dv.add(ws.cell(row=IN[key], column=3))

    for key in {
        "permanent_count", "contractor_limit", "contractor_count", "contractor_ramp_days",
        "correction_days", "endorsement_days", "ecard_days", "template_limit", "template_lead_days",
        "automation_build_days", "max_correction_loops", "total_lives", "client_count",
        "contractor_delay_days",
    }:
        dv = DataValidation(type="whole", operator="greaterThanOrEqual", formula1="0", allow_blank=False)
        ws.add_data_validation(dv)
        dv.add(ws.cell(row=IN[key], column=3))

    for col, width in {"A": 22, "B": 46, "C": 22, "D": 30, "E": 60}.items():
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A5"
    ws.sheet_view.showGridLines = False
    return ws, IN


def build_client_schedule(wb, IN):
    ws = wb.create_sheet("Client Schedule")
    style_title(ws, "Client Schedule - 25 Clients, 45,000 Lives", 14)
    ws.merge_cells("A2:N2")
    c = ws["A2"]
    c.value = (
        "Source: research/client-schedule.csv, verified against the assignment. "
        "Template selection and send dates are editable. Template validity is formula-driven."
    )
    c.font = NOTE_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    headers = [
        "Client ID", "Lives", "Data Date", "Insurer", "Template Selected?",
        "Template Send Date", "Selection Rank", "Lead Days Used", "Lead Time OK?",
        "Template Eligible?", "Effective Error Rate", "Expected Initial Error Records",
        "Template Client Name", "Notes",
    ]
    style_header(ws, 4, headers)
    selected_ids = ["Client A", "Client B", "Client C", "Client R", "Client W"]
    templates, sends = with_template(selected_ids)
    for i, client in enumerate(BASE_CLIENTS):
        r = 5 + i
        ws.cell(row=r, column=1, value=client.client_id)
        ws.cell(row=r, column=2, value=client.lives)
        ws.cell(row=r, column=3, value=client.data_date)
        ws.cell(row=r, column=4, value=client.insurer)
        ws.cell(row=r, column=5, value="Yes" if templates.get(client.client_id) else "No")
        ws.cell(row=r, column=6, value=sends.get(client.client_id))
        ws.cell(row=r, column=7, value=f'=IF($E{r}="Yes",COUNTIF($E$5:E{r},"Yes"),"")')
        ws.cell(
            row=r,
            column=8,
            value=(
                f'=IF($F{r}="","",IF(Inputs!$C${IN["template_lead_basis"]}="Working",'
                f'IF($C{r}<=$F{r}+1,0,NETWORKDAYS.INTL($F{r}+1,$C{r}-1,11)),$C{r}-$F{r}))'
            ),
        )
        ws.cell(
            row=r,
            column=9,
            value=f'=IF($F{r}="",FALSE,$H{r}>=Inputs!$C${IN["template_lead_days"]})',
        )
        ws.cell(
            row=r,
            column=10,
            value=f'=IF($E{r}="Yes",AND($I{r},$G{r}<=Inputs!$C${IN["template_limit"]}),FALSE)',
        )
        ws.cell(
            row=r,
            column=11,
            value=f'=IF($J{r},Inputs!$C${IN["template_error_rate"]},Inputs!$C${IN["error_rate"]})',
        )
        ws.cell(row=r, column=12, value=f'=$B{r}*$K{r}')
        ws.cell(row=r, column=13, value=f'=IF($J{r},$A{r},"")')
        ws.cell(
            row=r,
            column=14,
            value="Selected template client" if templates.get(client.client_id) else "",
        )
        for col in range(1, 15):
            cell = ws.cell(row=r, column=col)
            style_body(cell, wrap=(col == 14))
        for col in (2, 8, 12):
            ws.cell(row=r, column=col).number_format = "#,##0.0"
        for col in (3, 6):
            ws.cell(row=r, column=col).number_format = "yyyy-mm-dd"
        ws.cell(row=r, column=11).number_format = "0%"
        ws.cell(row=r, column=5).fill = INPUT_FILL
        ws.cell(row=r, column=6).fill = INPUT_FILL
        ws.cell(row=r, column=14).fill = INPUT_FILL

    r = 30
    ws.cell(row=r, column=1, value="TOTAL")
    ws.cell(row=r, column=2, value="=SUM(B5:B29)")
    ws.cell(row=r, column=12, value="=SUM(L5:L29)")
    for col in range(1, 15):
        c = ws.cell(row=r, column=col)
        c.font = Font(bold=True)
        c.fill = SECTION_FILL
        c.border = BORDER
    ws.cell(row=r, column=2).number_format = "#,##0"
    ws.cell(row=r, column=12).number_format = "#,##0.0"

    for col, width in {
        "A": 14, "B": 11, "C": 12, "D": 12, "E": 16, "F": 16, "G": 12,
        "H": 12, "I": 12, "J": 14, "K": 15, "L": 20, "M": 20, "N": 30,
    }.items():
        ws.column_dimensions[col].width = width
    dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False)
    ws.add_data_validation(dv)
    dv.add("E5:E29")
    ws.freeze_panes = "A5"
    ws.auto_filter.ref = "A4:N29"
    ws.sheet_view.showGridLines = False
    return ws


def build_daily_model(wb, IN):
    ws = wb.create_sheet("Daily Model")
    headers = [
        ("date", "Date", 11),
        ("weekday", "Day", 6),
        ("workday", "Working Day?", 9),
        ("day_index", "Day #", 6),
        ("new_original", "New Original Records", 12),
        ("corr1_tpl_due", "Corr. 1 Template Due", 12),
        ("corr1_non_due", "Corr. 1 Non-Template Due", 12),
        ("corr2_tpl_due", "Corr. 2 Template Due", 12),
        ("corr2_non_due", "Corr. 2 Non-Template Due", 12),
        ("total_ready", "Total Ready Today", 11),
        ("opening_queue", "Opening Backlog", 11),
        ("available", "Available Work", 11),
        ("permanent_capacity", "Permanent Capacity", 11),
        ("contractor_count", "Contractor Productive Count", 10),
        ("contractor_ramp_day", "Contractor Ramp Day", 9),
        ("contractor_rate", "Contractor Rate", 10),
        ("contractor_capacity", "Contractor Capacity", 11),
        ("automation_live", "Automation Live?", 10),
        ("total_capacity", "Total Processing Capacity", 12),
        ("processed", "Records Processed", 11),
        ("closing_queue", "Closing Backlog", 11),
        ("proc_orig_tpl", "Processed Original Template", 11),
        ("proc_orig_non", "Processed Original Non-Template", 11),
        ("proc_corr1_tpl", "Processed Corr. 1 Template", 11),
        ("proc_corr1_non", "Processed Corr. 1 Non-Template", 11),
        ("proc_corr2_tpl", "Processed Corr. 2 Template", 11),
        ("proc_corr2_non", "Processed Corr. 2 Non-Template", 11),
        ("caught_orig_tpl", "Caught Original Template", 11),
        ("caught_orig_non", "Caught Original Non-Template", 11),
        ("missed_orig_tpl", "Missed Original Template", 11),
        ("missed_orig_non", "Missed Original Non-Template", 11),
        ("caught_corr1_tpl", "Caught Corr. 1 Template", 11),
        ("caught_corr1_non", "Caught Corr. 1 Non-Template", 11),
        ("missed_corr1_tpl", "Missed Corr. 1 Template", 11),
        ("missed_corr1_non", "Missed Corr. 1 Non-Template", 11),
        ("clean_original", "Clean Original Uploaded", 11),
        ("clean_correction", "Clean Corrected Uploaded", 11),
        ("good_uploads", "Good Uploads", 11),
        ("bad_uploads", "Bad Uploads (Missed Errors)", 11),
        ("total_uploads", "Total Uploads", 11),
        ("endorsements", "Endorsements Received", 11),
        ("rejections", "Rejections Received", 11),
        ("ecards", "E-cards Generated", 11),
        ("cum_ecards", "Cumulative Unique Lives E-carded", 14),
        ("cum_processed", "Cumulative Processed", 12),
        ("awaiting_hr", "Awaiting HR / Rejection Return", 12),
        ("awaiting_insurer", "Awaiting Insurer Response", 12),
        ("contractor_cost", "Contractor Cost Today", 11),
        ("cumulative_cost", "Cumulative Contractor Cost", 12),
    ]
    DM = {key: get_column_letter(i + 1) for i, (key, _, _) in enumerate(headers)}
    style_title(ws, "Daily Model - 15 February to 1 April 2027", len(headers))
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(headers))
    c = ws["A2"]
    c.value = (
        "One row per calendar day, including Sundays. Capacity is zero on Sunday. "
        "Insurance and correction delays are calendar days. FIFO allocation detail is on the FIFO Ledger sheet."
    )
    c.font = NOTE_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    style_header(ws, 4, [h[1] for h in headers])
    for key, _, width in headers:
        ws.column_dimensions[DM[key]].width = width

    for i in range(46):
        r = DAILY_FIRST + i
        d = MODEL_START + timedelta(days=i)
        di = i + 1
        ws.cell(row=r, column=1, value=d)
        ws.cell(row=r, column=2, value=f'=TEXT($A{r},"ddd")')
        ws.cell(row=r, column=3, value=f'=IF(WEEKDAY($A{r},2)=7,0,1)')
        ws.cell(row=r, column=4, value=di)
        ws.cell(
            row=r, column=5,
            value=f"=SUMIFS('Client Schedule'!$B$5:$B$29,'Client Schedule'!$C$5:$C$29,$A{r})",
        )
        caught_tpl_ref = f'${DM["caught_orig_tpl"]}{r-3}' if di > 3 else "0"
        missed_tpl_ref = f'${DM["missed_orig_tpl"]}{r-7}' if di > 7 else "0"
        caught_non_ref = f'${DM["caught_orig_non"]}{r-3}' if di > 3 else "0"
        missed_non_ref = f'${DM["missed_orig_non"]}{r-7}' if di > 7 else "0"
        caught_corr_tpl_ref = f'${DM["caught_corr1_tpl"]}{r-3}' if di > 3 else "0"
        missed_corr_tpl_ref = f'${DM["missed_corr1_tpl"]}{r-7}' if di > 7 else "0"
        caught_corr_non_ref = f'${DM["caught_corr1_non"]}{r-3}' if di > 3 else "0"
        missed_corr_non_ref = f'${DM["missed_corr1_non"]}{r-7}' if di > 7 else "0"
        ws.cell(row=r, column=6, value=f'={caught_tpl_ref}+{missed_tpl_ref}')
        ws.cell(row=r, column=7, value=f'={caught_non_ref}+{missed_non_ref}')
        ws.cell(
            row=r, column=8,
            value=(
                f'=IF(AND(Inputs!$C${IN["re_error_enabled"]}="Yes",'
                f'Inputs!$C${IN["max_correction_loops"]}>=2),'
                f'{caught_corr_tpl_ref}+{missed_corr_tpl_ref},0)'
            ),
        )
        ws.cell(
            row=r, column=9,
            value=(
                f'=IF(AND(Inputs!$C${IN["re_error_enabled"]}="Yes",'
                f'Inputs!$C${IN["max_correction_loops"]}>=2),'
                f'{caught_corr_non_ref}+{missed_corr_non_ref},0)'
            ),
        )
        ws.cell(row=r, column=10, value=f'=SUM($E{r}:$I{r})')
        ws.cell(
            row=r, column=11,
            value="=0" if di == 1 else f'=${DM["closing_queue"]}{r-1}',
        )
        ws.cell(row=r, column=12, value=f'=${DM["opening_queue"]}{r}+${DM["total_ready"]}{r}')
        ws.cell(
            row=r, column=13,
            value=(
                f'=Inputs!$C${IN["permanent_count"]}*'
                f'IF(${DM["automation_live"]}{r}=1,Inputs!$C${IN["automation_rate"]},'
                f'Inputs!$C${IN["permanent_rate"]})*${DM["workday"]}{r}'
            ),
        )
        ws.cell(
            row=r, column=14,
            value=(
                f'=IF(AND(Inputs!$C${IN["contractor_count"]}>0,'
                f'Inputs!$C${IN["contractor_first_productive"]}<>"",'
                f'$A{r}>=Inputs!$C${IN["contractor_first_productive"]},'
                f'$A{r}<=Inputs!$C${IN["contractor_cost_end"]},${DM["workday"]}{r}=1),'
                f'Inputs!$C${IN["contractor_count"]},0)'
            ),
        )
        ws.cell(
            row=r, column=15,
            value=(
                f'=IF(OR(Inputs!$C${IN["contractor_count"]}=0,'
                f'Inputs!$C${IN["contractor_first_productive"]}="",'
                f'$A{r}<Inputs!$C${IN["contractor_first_productive"]}),0,'
                f'NETWORKDAYS.INTL(Inputs!$C${IN["contractor_first_productive"]},$A{r},11))'
            ),
        )
        ws.cell(
            row=r, column=16,
            value=(
                f'=IF(${DM["contractor_count"]}{r}=0,0,'
                f'IF(${DM["automation_live"]}{r}=1,'
                f'IF(Inputs!$C${IN["automation_absolute_450"]}="Yes",Inputs!$C${IN["automation_rate"]},'
                f'IF(${DM["contractor_ramp_day"]}{r}<=Inputs!$C${IN["contractor_ramp_days"]},'
                f'Inputs!$C${IN["automation_rate"]}*Inputs!$C${IN["contractor_ramp_pct"]},'
                f'Inputs!$C${IN["automation_rate"]})),'
                f'IF(${DM["contractor_ramp_day"]}{r}<=Inputs!$C${IN["contractor_ramp_days"]},'
                f'Inputs!$C${IN["contractor_full_rate"]}*Inputs!$C${IN["contractor_ramp_pct"]},'
                f'Inputs!$C${IN["contractor_full_rate"]})))'
            ),
        )
        ws.cell(row=r, column=17, value=f'=${DM["contractor_count"]}{r}*${DM["contractor_rate"]}{r}')
        ws.cell(
            row=r, column=18,
            value=(
                f'=IF(AND(Inputs!$C${IN["automation_enabled"]}="Yes",'
                f'Inputs!$C${IN["automation_go_live"]}<>"",'
                f'$A{r}>=Inputs!$C${IN["automation_go_live"]}),1,0)'
            ),
        )
        ws.cell(
            row=r, column=19,
            value=f'=ROUNDDOWN(${DM["permanent_capacity"]}{r}+${DM["contractor_capacity"]}{r},0)',
        )
        ws.cell(
            row=r, column=20,
            value=f'=MIN(${DM["available"]}{r},${DM["total_capacity"]}{r})',
        )
        ws.cell(row=r, column=21, value=f'=${DM["available"]}{r}-${DM["processed"]}{r}')

        daycol = LEDGER_DAY_COLS[di]
        day_range = f"'FIFO Ledger'!${daycol}${LEDGER_FIRST}:${daycol}${LEDGER_LAST}"
        type_range = f"'FIFO Ledger'!$C${LEDGER_FIRST}:$C${LEDGER_LAST}"
        attempt_range = f"'FIFO Ledger'!$D${LEDGER_FIRST}:$D${LEDGER_LAST}"
        group_range = f"'FIFO Ledger'!$E${LEDGER_FIRST}:$E${LEDGER_LAST}"
        ws.cell(row=r, column=22, value=f'=SUMIFS({day_range},{type_range},"Original",{group_range},"Template")')
        ws.cell(row=r, column=23, value=f'=SUMIFS({day_range},{type_range},"Original",{group_range},"NonTemplate")')
        ws.cell(row=r, column=24, value=f'=SUMIFS({day_range},{type_range},"Correction",{attempt_range},1,{group_range},"Template")')
        ws.cell(row=r, column=25, value=f'=SUMIFS({day_range},{type_range},"Correction",{attempt_range},1,{group_range},"NonTemplate")')
        ws.cell(row=r, column=26, value=f'=SUMIFS({day_range},{type_range},"Correction",{attempt_range},2,{group_range},"Template")')
        ws.cell(row=r, column=27, value=f'=SUMIFS({day_range},{type_range},"Correction",{attempt_range},2,{group_range},"NonTemplate")')

        ws.cell(
            row=r, column=28,
            value=f'=${DM["proc_orig_tpl"]}{r}*Inputs!$C${IN["template_error_rate"]}*Inputs!$C${IN["catch_rate"]}',
        )
        ws.cell(
            row=r, column=29,
            value=f'=${DM["proc_orig_non"]}{r}*Inputs!$C${IN["error_rate"]}*Inputs!$C${IN["catch_rate"]}',
        )
        ws.cell(
            row=r, column=30,
            value=f'=${DM["proc_orig_tpl"]}{r}*Inputs!$C${IN["template_error_rate"]}*(1-Inputs!$C${IN["catch_rate"]})',
        )
        ws.cell(
            row=r, column=31,
            value=f'=${DM["proc_orig_non"]}{r}*Inputs!$C${IN["error_rate"]}*(1-Inputs!$C${IN["catch_rate"]})',
        )
        rework = f'AND(Inputs!$C${IN["re_error_enabled"]}="Yes",Inputs!$C${IN["max_correction_loops"]}>=2)'
        ws.cell(
            row=r, column=32,
            value=f'=IF({rework},${DM["proc_corr1_tpl"]}{r}*Inputs!$C${IN["template_error_rate"]}*Inputs!$C${IN["catch_rate"]},0)',
        )
        ws.cell(
            row=r, column=33,
            value=f'=IF({rework},${DM["proc_corr1_non"]}{r}*Inputs!$C${IN["error_rate"]}*Inputs!$C${IN["catch_rate"]},0)',
        )
        ws.cell(
            row=r, column=34,
            value=f'=IF({rework},${DM["proc_corr1_tpl"]}{r}*Inputs!$C${IN["template_error_rate"]}*(1-Inputs!$C${IN["catch_rate"]}),0)',
        )
        ws.cell(
            row=r, column=35,
            value=f'=IF({rework},${DM["proc_corr1_non"]}{r}*Inputs!$C${IN["error_rate"]}*(1-Inputs!$C${IN["catch_rate"]}),0)',
        )
        ws.cell(
            row=r, column=36,
            value=f'=${DM["proc_orig_tpl"]}{r}+${DM["proc_orig_non"]}{r}-SUM(${DM["caught_orig_tpl"]}{r}:${DM["missed_orig_non"]}{r})',
        )
        ws.cell(
            row=r, column=37,
            value=f'=SUM(${DM["proc_corr1_tpl"]}{r}:${DM["proc_corr2_non"]}{r})-SUM(${DM["caught_corr1_tpl"]}{r}:${DM["missed_corr1_non"]}{r})',
        )
        ws.cell(row=r, column=38, value=f'=${DM["clean_original"]}{r}+${DM["clean_correction"]}{r}')
        ws.cell(row=r, column=39, value=f'=SUM(${DM["missed_orig_tpl"]}{r}:${DM["missed_orig_non"]}{r})+SUM(${DM["missed_corr1_tpl"]}{r}:${DM["missed_corr1_non"]}{r})')
        ws.cell(row=r, column=40, value=f'=${DM["good_uploads"]}{r}+${DM["bad_uploads"]}{r}')
        ws.cell(row=r, column=41, value=f'=IF($D{r}>4,${DM["good_uploads"]}{r-4},0)')
        ws.cell(row=r, column=42, value=f'=IF($D{r}>4,${DM["bad_uploads"]}{r-4},0)')
        ecard_good_ref = f'${DM["good_uploads"]}{r-5}' if di > 5 else "0"
        ws.cell(row=r, column=43, value=f'=IF($D{r}>5,{ecard_good_ref},0)')
        ws.cell(
            row=r, column=44,
            value=f'=${DM["ecards"]}{r}' if di == 1 else f'=${DM["cum_ecards"]}{r-1}+${DM["ecards"]}{r}',
        )
        ws.cell(
            row=r, column=45,
            value=f'=${DM["processed"]}{r}' if di == 1 else f'=${DM["cum_processed"]}{r-1}+${DM["processed"]}{r}',
        )
        ws.cell(
            row=r, column=46,
            value=(
                f'=SUM(${DM["caught_orig_tpl"]}$5:${DM["missed_corr1_non"]}{r})'
                f'-SUM(${DM["corr1_tpl_due"]}$5:${DM["corr2_non_due"]}{r})'
            ),
        )
        ws.cell(
            row=r, column=47,
            value=(
                f'=SUMIFS(${DM["good_uploads"]}$5:${DM["good_uploads"]}$50,'
                f'$A$5:$A$50,">="&$A{r}-4,$A$5:$A$50,"<="&$A{r})'
                f'+SUMIFS(${DM["bad_uploads"]}$5:${DM["bad_uploads"]}$50,'
                f'$A$5:$A$50,">="&$A{r}-3,$A$5:$A$50,"<="&$A{r})'
            ),
        )
        ws.cell(row=r, column=48, value=f'=${DM["contractor_count"]}{r}*Inputs!$C${IN["contractor_cost_per_day"]}')
        ws.cell(
            row=r, column=49,
            value=f'=${DM["contractor_cost"]}{r}' if di == 1 else f'=${DM["cumulative_cost"]}{r-1}+${DM["contractor_cost"]}{r}',
        )

        for col in range(1, len(headers) + 1):
            style_body(ws.cell(row=r, column=col))
        ws.cell(row=r, column=1).number_format = "yyyy-mm-dd"
        for col in range(5, len(headers) + 1):
            ws.cell(row=r, column=col).number_format = "#,##0.0"

    ws.freeze_panes = "E5"
    ws.auto_filter.ref = f"A4:{get_column_letter(len(headers))}{DAILY_LAST}"
    ws.sheet_view.showGridLines = False
    return ws, DM


def build_fifo_ledger(wb, DM):
    ws = wb.create_sheet("FIFO Ledger")
    rows = []
    seq = 0
    for idx, client in enumerate(BASE_CLIENTS):
        seq += 1
        rows.append(
            {
                "kind": "original",
                "client": client.client_id,
                "client_row": 5 + idx,
                "ready": client.data_date,
                "type": "Original",
                "attempt": 0,
                "group": None,
                "type_order": 1,
                "group_order": 0,
                "seq": seq,
            }
        )
    for di in range(1, 47):
        d = MODEL_START + timedelta(days=di - 1)
        for attempt in (1, 2):
            for group in ("Template", "NonTemplate"):
                seq += 1
                rows.append(
                    {
                        "kind": "correction",
                        "client": f"{group} correction pool",
                        "client_row": None,
                        "ready": d,
                        "type": "Correction",
                        "attempt": attempt,
                        "group": group,
                        "type_order": 0,
                        "group_order": 0 if group == "Template" else 1,
                        "seq": seq,
                        "day_index": di,
                    }
                )
    rows.sort(key=lambda x: (x["ready"], x["type_order"], x["attempt"], x["group_order"], x["seq"]))

    headers = [
        "Pool ID", "Ready Date", "Type", "Attempt", "Group", "Client / Pool",
        "Count", "Order", "Cumulative Ready Before", "Cumulative Ready Through",
    ] + [f"Day {i}" for i in range(1, 47)] + ["Total Processed"]
    style_title(ws, "FIFO Ledger - Cohort Allocation Used by Daily Model", len(headers))
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(headers))
    c = ws["A2"]
    c.value = (
        "Supporting sheet. Rows are ordered by ready date; corrections are processed before new originals when they become ready on the same day. "
        "Template corrections are processed before non-template corrections. Do not edit the allocation columns."
    )
    c.font = NOTE_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    style_header(ws, 4, headers)
    for j, h in enumerate(headers, start=1):
        ws.column_dimensions[get_column_letter(j)].width = 9 if j >= 11 else (15 if j <= 6 else 12)
    ws.column_dimensions["A"].width = 24
    ws.column_dimensions["F"].width = 26
    ws.row_dimensions[4].height = 42

    due_col = {
        (1, "Template"): DM["corr1_tpl_due"],
        (1, "NonTemplate"): DM["corr1_non_due"],
        (2, "Template"): DM["corr2_tpl_due"],
        (2, "NonTemplate"): DM["corr2_non_due"],
    }

    for i, spec in enumerate(rows):
        r = LEDGER_FIRST + i
        ws.cell(row=r, column=1, value=f"P{i + 1:03d}")
        ws.cell(row=r, column=2, value=spec["ready"])
        ws.cell(row=r, column=3, value=spec["type"])
        ws.cell(row=r, column=4, value=spec["attempt"])
        if spec["kind"] == "original":
            csr = spec["client_row"]
            ws.cell(row=r, column=5, value=f"=IF('Client Schedule'!$J{csr},\"Template\",\"NonTemplate\")")
            ws.cell(row=r, column=6, value=f"='Client Schedule'!$A{csr}")
            ws.cell(row=r, column=7, value=f"='Client Schedule'!$B{csr}")
        else:
            ws.cell(row=r, column=5, value=spec["group"])
            ws.cell(row=r, column=6, value=spec["client"])
            dmr = 4 + spec["day_index"]
            ws.cell(row=r, column=7, value=f"='Daily Model'!${due_col[(spec['attempt'], spec['group'])]}{dmr}")
        ws.cell(row=r, column=8, value=i + 1)
        ws.cell(row=r, column=9, value="=0" if i == 0 else f"=${get_column_letter(10)}{r - 1}")
        ws.cell(row=r, column=10, value=f"=${get_column_letter(9)}{r}+${get_column_letter(7)}{r}")
        for di, col in LEDGER_DAY_COLS.items():
            d = MODEL_START + timedelta(days=di - 1)
            dmr = 4 + di
            prev = "0" if di == 1 else f"'Daily Model'!${DM['cum_processed']}{dmr - 1}"
            # A cohort cannot be allocated before its ready date. Omitting future
            # cohorts from earlier-day formulas prevents a circular dependency:
            # today's caught errors create future correction cohorts.
            if spec["ready"] > d:
                allocation_formula = "=0"
            else:
                allocation_formula = (
                    f"=MAX(0,MIN($J{r},'Daily Model'!${DM['cum_processed']}{dmr})"
                    f"-MAX($I{r},{prev}))"
                )
            ws.cell(row=r, column=11 + di - 1, value=allocation_formula)
        ws.cell(row=r, column=LEDGER_TOTAL_INDEX, value=f"=SUM({LEDGER_DAY_COLS[1]}{r}:{LEDGER_DAY_COLS[46]}{r})")
        for col in range(1, len(headers) + 1):
            cell = ws.cell(row=r, column=col)
            cell.border = BORDER
            cell.font = SMALL_FONT
            cell.alignment = Alignment(horizontal="center" if col >= 7 else "left", vertical="center")
        ws.cell(row=r, column=2).number_format = "yyyy-mm-dd"
        for col in (7, 9, 10, LEDGER_TOTAL_INDEX):
            ws.cell(row=r, column=col).number_format = "#,##0.0"
        for di in range(1, 47):
            ws.cell(row=r, column=11 + di - 1).number_format = "#,##0.0"

    total_row = LEDGER_LAST + 1
    ws.cell(row=total_row, column=1, value="TOTAL")
    ws.cell(row=total_row, column=7, value=f"=SUM(G{LEDGER_FIRST}:G{LEDGER_LAST})")
    for di in range(1, 47):
        col = 11 + di - 1
        ws.cell(row=total_row, column=col, value=f"=SUM({get_column_letter(col)}{LEDGER_FIRST}:{get_column_letter(col)}{LEDGER_LAST})")
    ws.cell(row=total_row, column=LEDGER_TOTAL_INDEX, value=f"=SUM({LEDGER_TOTAL_COL}{LEDGER_FIRST}:{LEDGER_TOTAL_COL}{LEDGER_LAST})")
    for col in range(1, len(headers) + 1):
        c = ws.cell(row=total_row, column=col)
        c.font = Font(bold=True)
        c.fill = SECTION_FILL
        c.border = BORDER
    ws.cell(row=total_row, column=7).number_format = "#,##0.0"
    ws.cell(row=total_row, column=LEDGER_TOTAL_INDEX).number_format = "#,##0.0"

    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:{LEDGER_TOTAL_COL}{LEDGER_LAST}"
    ws.sheet_view.showGridLines = False
    return ws, LEDGER_DAY_COLS, LEDGER_TOTAL_COL, LEDGER_FIRST, LEDGER_LAST


def build_results(wb, IN, DM, scenario_rows):
    ws = wb.create_sheet("Results")
    style_title(ws, "Results - Live Active Scenario and Saved Scenario Runs", 13)
    ws.merge_cells("A2:M2")
    c = ws["A2"]
    c.value = (
        "The live active scenario is driven by Inputs. The saved scenario table below records runs generated by the independent model engine; "
        "to reproduce a row, set the live inputs to the values shown."
    )
    c.font = NOTE_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[2].height = 34
    style_header(ws, 4, ["Metric", "Value", "Unit"] + [""] * 10)
    ws.merge_cells("A4:C4")
    ws["A4"] = "Live active scenario"
    ws["A4"].font = HEADER_FONT
    ws["A4"].fill = HEADER_FILL
    ws["A4"].alignment = Alignment(horizontal="center", vertical="center")

    live = [
        ("scenario_label", "Scenario label", f"=Inputs!$C${IN['scenario_label']}", "", None),
        ("total_lives", "Total covered lives", "=SUM('Client Schedule'!$B$5:$B$29)", "lives", "#,##0"),
        ("ecards", "E-cards by cutoff", f'=SUMIFS(\'Daily Model\'!${DM["ecards"]}$5:${DM["ecards"]}$50,\'Daily Model\'!$A$5:$A$50,"<="&Inputs!$C${IN["ecard_cutoff"]})', "lives", "#,##0.0"),
        ("remaining", "Remaining lives without e-cards by cutoff", None, "lives", "#,##0.0"),
        ("deadline_met", "1 April coverage deadline met?", None, "YES/NO", None),
        ("last_upload", "Last upload date in model", f'=IF(SUM(\'Daily Model\'!${DM["total_uploads"]}$5:${DM["total_uploads"]}$50)=0,"",SUMPRODUCT(MAX((\'Daily Model\'!${DM["total_uploads"]}$5:${DM["total_uploads"]}$50>0)*\'Daily Model\'!$A$5:$A$50)))', "date", "yyyy-mm-dd"),
        ("last_upload_safe", "Last upload on or before safe date?", None, "YES/NO", None),
        ("processed", "Total records processed", f'=SUM(\'Daily Model\'!${DM["processed"]}$5:${DM["processed"]}$50)', "records", "#,##0.0"),
        ("uploads", "Total records uploaded", f'=SUM(\'Daily Model\'!${DM["total_uploads"]}$5:${DM["total_uploads"]}$50)', "records", "#,##0.0"),
        ("good", "Total good uploads", f'=SUM(\'Daily Model\'!${DM["good_uploads"]}$5:${DM["good_uploads"]}$50)', "records", "#,##0.0"),
        ("bad", "Total bad uploads (missed errors)", f'=SUM(\'Daily Model\'!${DM["bad_uploads"]}$5:${DM["bad_uploads"]}$50)', "records", "#,##0.0"),
        ("permanent_capacity", "Total permanent capacity", f'=SUM(\'Daily Model\'!${DM["permanent_capacity"]}$5:${DM["permanent_capacity"]}$50)', "records", "#,##0.0"),
        ("contractor_count", "Contractor headcount", f"=Inputs!$C${IN['contractor_count']}", "people", "#,##0"),
        ("contractor_first", "Contractor first productive day", f"=Inputs!$C${IN['contractor_first_productive']}", "date", "yyyy-mm-dd"),
        ("contractor_days", "Contractor productive days", f'=COUNTIF(\'Daily Model\'!${DM["contractor_cost"]}$5:${DM["contractor_cost"]}$50,">0")', "days", "#,##0"),
        ("contractor_cost", "Total contractor cost", f'=SUM(\'Daily Model\'!${DM["contractor_cost"]}$5:${DM["contractor_cost"]}$50)', "INR", "#,##0"),
        ("automation_request", "Automation request date", f"=Inputs!$C${IN['automation_request_date']}", "date", "yyyy-mm-dd"),
        ("automation_day1", "Automation build day 1", f"=Inputs!$C${IN['automation_day1']}", "date", "yyyy-mm-dd"),
        ("automation_day10", "Automation build day 10", f"=Inputs!$C${IN['automation_day10']}", "date", "yyyy-mm-dd"),
        ("automation_go_live", "Automation go-live", f"=Inputs!$C${IN['automation_go_live']}", "date", "yyyy-mm-dd"),
        ("template_clients", "HR template clients selected", '=IF(COUNTIF(\'Client Schedule\'!$M$5:$M$29,"?*")=0,"None","See Client Schedule tab")', "clients", None),
        ("error_reduction", "Estimated initial error reduction", f"=SUMPRODUCT('Client Schedule'!$B$5:$B$29,(Inputs!$C${IN['error_rate']}-'Client Schedule'!$K$5:$K$29))", "records", "#,##0.0"),
        ("peak", "Peak backlog", f'=MAX(\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50)', "records", "#,##0.0"),
        ("peak_date", "Peak backlog date", f'=INDEX(\'Daily Model\'!$A$5:$A$50,MATCH(MAX(\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50),\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50,0))', "date", "yyyy-mm-dd"),
        ("backlog_days", "Days with a backlog", f'=COUNTIF(\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50,">0")', "days", "#,##0"),
        ("last_backlog", "Last date with a backlog", f'=IF(COUNTIF(\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50,">0")=0,"",SUMPRODUCT(MAX((\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50>0)*\'Daily Model\'!$A$5:$A$50)))', "date", "yyyy-mm-dd"),
        ("safe_upload", "Last safe upload date (calculated)", f"=Inputs!$C${IN['last_safe_upload_calc']}", "date", "yyyy-mm-dd"),
        ("safe_caught", "Last safe error arrival - caught path", f"=Inputs!$C${IN['last_safe_upload_calc']}-Inputs!$C${IN['correction_days']}", "date", "yyyy-mm-dd"),
        ("safe_missed", "Last safe error arrival - missed path", f"=Inputs!$C${IN['last_safe_upload_calc']}-Inputs!$C${IN['endorsement_days']}-Inputs!$C${IN['correction_days']}", "date", "yyyy-mm-dd"),
        ("ecards_after", "E-cards after cutoff", f'=SUMIFS(\'Daily Model\'!${DM["ecards"]}$5:${DM["ecards"]}$50,\'Daily Model\'!$A$5:$A$50,">"&Inputs!$C${IN["ecard_cutoff"]})', "lives", "#,##0.0"),
        ("backlog_cutoff", "Backlog at cutoff", f'=INDEX(\'Daily Model\'!${DM["closing_queue"]}$5:${DM["closing_queue"]}$50,MATCH(Inputs!$C${IN["ecard_cutoff"]},\'Daily Model\'!$A$5:$A$50,0))', "records", "#,##0.0"),
        ("awaiting_hr", "Awaiting HR / rejection return at cutoff", f'=INDEX(\'Daily Model\'!${DM["awaiting_hr"]}$5:${DM["awaiting_hr"]}$50,MATCH(Inputs!$C${IN["ecard_cutoff"]},\'Daily Model\'!$A$5:$A$50,0))', "records", "#,##0.0"),
        ("awaiting_insurer", "Awaiting insurer at cutoff", f'=INDEX(\'Daily Model\'!${DM["awaiting_insurer"]}$5:${DM["awaiting_insurer"]}$50,MATCH(Inputs!$C${IN["ecard_cutoff"]},\'Daily Model\'!$A$5:$A$50,0))', "records", "#,##0.0"),
    ]

    LR = {}
    r = 6
    for key, label, formula, unit, fmt in live:
        LR[key] = r
        ws.cell(row=r, column=1, value=label)
        c = ws.cell(row=r, column=2)
        if key == "remaining":
            c.value = f"=$B${LR['total_lives']}-$B${LR['ecards']}"
        elif key == "deadline_met":
            c.value = f'=IF($B${LR["remaining"]}<=0.5,"YES","NO")'
        elif key == "last_upload_safe":
            c.value = (
                f'=IF($B${LR["last_upload"]}="","NO",'
                f'IF($B${LR["last_upload"]}<=Inputs!$C${IN["last_safe_upload_calc"]},"YES","NO"))'
            )
        else:
            c.value = formula
        ws.cell(row=r, column=3, value=unit)
        if fmt:
            c.number_format = fmt
        for col in range(1, 4):
            style_body(ws.cell(row=r, column=col), wrap=(col == 1))
        if key in {"deadline_met", "last_upload_safe"}:
            c.font = Font(bold=True)
        r += 1

    for key in ("deadline_met", "last_upload_safe"):
        rr = LR[key]
        ws.conditional_formatting.add(
            f"B{rr}",
            FormulaRule(formula=[f'$B${rr}="YES"'], fill=PASS_FILL, font=Font(color=DARK_GREEN, bold=True)),
        )
        ws.conditional_formatting.add(
            f"B{rr}",
            FormulaRule(
                formula=[f'$B${rr}="NO"'],
                fill=FAIL_FILL if key == "deadline_met" else WARN_FILL,
                font=Font(color=DARK_RED if key == "deadline_met" else "9C6500", bold=True),
            ),
        )

    start = r + 2
    ws.merge_cells(start_row=start, start_column=1, end_row=start, end_column=13)
    c = ws.cell(row=start, column=1, value="Saved scenario runs (model-engine generated; not live formulas)")
    c.font = SECTION_FONT
    c.fill = SECTION_FILL
    c.border = BORDER
    headers = [
        "Scenario", "Contractors", "Decision Date", "Template Clients", "Automation Request",
        "Automation Go-live", "E-cards by Cutoff", "Misses by Cutoff", "Deadline Met?",
        "Contractor Cost", "Peak Backlog", "Peak Backlog Date", "Last Upload",
    ]
    hr = start + 1
    style_header(ws, hr, headers)
    for i, row in enumerate(scenario_rows):
        rr = hr + 1 + i
        vals = [
            row["scenario"], row["contractor_count"], row["decision_date"], row["template_clients"],
            row["automation_request"], row["automation_go_live"], row["ecards"], row["misses"],
            "YES" if row["deadline_met"] else "NO", row["cost"], row["peak_backlog"],
            row["peak_backlog_date"], row["last_upload"],
        ]
        for j, v in enumerate(vals, start=1):
            c = ws.cell(row=rr, column=j, value=v)
            style_body(c, wrap=(j in {1, 4}))
        for j in (2, 7, 8, 10, 11):
            ws.cell(row=rr, column=j).number_format = "#,##0.0"
        for j in (3, 5, 6, 12, 13):
            ws.cell(row=rr, column=j).number_format = "yyyy-mm-dd"
        status_cell = ws.cell(row=rr, column=9)
        status_cell.fill = PASS_FILL if row["deadline_met"] else FAIL_FILL
        status_cell.font = Font(bold=True, color=DARK_GREEN if row["deadline_met"] else DARK_RED)

    for col, width in {
        "A": 50, "B": 16, "C": 14, "D": 34, "E": 16, "F": 16, "G": 15, "H": 15,
        "I": 13, "J": 15, "K": 14, "L": 15, "M": 14,
    }.items():
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A6"
    ws.sheet_view.showGridLines = False
    return ws


def build_checks(wb, IN, DM, day_cols, ledger_total_col, ledger_first, ledger_last):
    ws = wb.create_sheet("Checks")
    style_title(ws, "Checks - Formula-Driven Integrity Tests", 6)
    ws.merge_cells("A2:F2")
    c = ws["A2"]
    c.value = "Every check is live. PASS/FAIL updates when inputs change. Tolerance is 0.5 record for floating expected values."
    c.font = NOTE_FONT
    c.alignment = Alignment(wrap_text=True, vertical="top")
    style_header(ws, 4, ["#", "Check", "Actual", "Threshold / expected", "Status", "What it protects"])

    checks = [
        ("Client rows", "=COUNTA('Client Schedule'!$A$5:$A$29)", f"=Inputs!$C${IN['client_count']}", "eq", "#,##0", "Client schedule sanity."),
        ("Total lives", "=SUM('Client Schedule'!$B$5:$B$29)", f"=Inputs!$C${IN['total_lives']}", "eq", "#,##0", "Covered lives control total."),
        ("No negative backlog", f"=MIN('Daily Model'!${DM['closing_queue']}$5:${DM['closing_queue']}$50)", "0", "ge", "#,##0.0", "Queue cannot go negative."),
        ("No negative processed", f"=MIN('Daily Model'!${DM['processed']}$5:${DM['processed']}$50)", "0", "ge", "#,##0.0", "Processing cannot be negative."),
        ("Processed <= available", f"=MAX(0,MAX('Daily Model'!${DM['processed']}$5:${DM['processed']}$50-'Daily Model'!${DM['available']}$5:${DM['available']}$50))", "0", "eq", "#,##0.0", "Cannot process unavailable work."),
        ("Processed <= capacity", f"=MAX(0,MAX('Daily Model'!${DM['processed']}$5:${DM['processed']}$50-'Daily Model'!${DM['total_capacity']}$5:${DM['total_capacity']}$50))", "0", "eq", "#,##0.0", "Cannot exceed daily capacity."),
        ("Uploads = good + bad", f"=ABS(SUM('Daily Model'!${DM['total_uploads']}$5:${DM['total_uploads']}$50)-SUM('Daily Model'!${DM['good_uploads']}$5:${DM['good_uploads']}$50)-SUM('Daily Model'!${DM['bad_uploads']}$5:${DM['bad_uploads']}$50))", "0", "eq", "#,##0.0", "Upload split reconciles."),
        ("Uploads = processed - caught", f"=ABS(SUM('Daily Model'!${DM['total_uploads']}$5:${DM['total_uploads']}$50)-(SUM('Daily Model'!${DM['processed']}$5:${DM['processed']}$50)-SUM('Daily Model'!${DM['caught_orig_tpl']}$5:${DM['caught_orig_non']}$50)-SUM('Daily Model'!${DM['caught_corr1_tpl']}$5:${DM['caught_corr1_non']}$50)))", "0", "eq", "#,##0.0", "Caught errors are not uploaded."),
        ("Bad uploads = missed errors", f"=ABS(SUM('Daily Model'!${DM['bad_uploads']}$5:${DM['bad_uploads']}$50)-SUM('Daily Model'!${DM['missed_orig_tpl']}$5:${DM['missed_orig_non']}$50)-SUM('Daily Model'!${DM['missed_corr1_tpl']}$5:${DM['missed_corr1_non']}$50))", "0", "eq", "#,##0.0", "Missed errors are the only bad uploads."),
        ("Cumulative e-cards <= total lives", f"=MAX('Daily Model'!${DM['cum_ecards']}$5:${DM['cum_ecards']}$50)", f"=Inputs!$C${IN['total_lives']}", "le", "#,##0.0", "Unique life count cannot exceed demand."),
        ("Final cumulative e-cards = daily sum", f"=ABS(INDEX('Daily Model'!${DM['cum_ecards']}$5:${DM['cum_ecards']}$50,46)-SUM('Daily Model'!${DM['ecards']}$5:${DM['ecards']}$50))", "0", "eq", "#,##0.0", "Cumulative count reconciles."),
        ("E-cards = good upload 5 days earlier", f"=ABS(SUM('Daily Model'!${DM['ecards']}$5:${DM['ecards']}$50)-SUM('Daily Model'!${DM['good_uploads']}$5:${DM['good_uploads']}$45))", "0", "eq", "#,##0.0", "Calendar-day e-card timing."),
        ("Endorsements = good upload 4 days earlier", f"=ABS(SUM('Daily Model'!${DM['endorsements']}$5:${DM['endorsements']}$50)-SUM('Daily Model'!${DM['good_uploads']}$5:${DM['good_uploads']}$46))", "0", "eq", "#,##0.0", "Calendar-day endorsement timing."),
        ("Original arrivals = total lives", f"=ABS(SUM('Daily Model'!${DM['new_original']}$5:${DM['new_original']}$50)-Inputs!$C${IN['total_lives']})", "0", "eq", "#,##0.0", "All demand arrives."),
        ("Opening backlog starts at zero", f"='Daily Model'!${DM['opening_queue']}$5", "0", "eq", "#,##0.0", "Model starts empty."),
        ("Queue balance", f"=MAX(INDEX(ABS('Daily Model'!${DM['closing_queue']}$5:${DM['closing_queue']}$50-('Daily Model'!${DM['opening_queue']}$5:${DM['opening_queue']}$50+'Daily Model'!${DM['total_ready']}$5:${DM['total_ready']}$50-'Daily Model'!${DM['processed']}$5:${DM['processed']}$50)),0,1))", "0", "eq", "#,##0.0", "Opening + arrivals - processed = closing."),
        ("Template selections <= limit", "=COUNTIF('Client Schedule'!$E$5:$E$29,\"Yes\")", f"=Inputs!$C${IN['template_limit']}", "le", "#,##0", "KAM bandwidth."),
        ("Template lead time respected", "=COUNTIFS('Client Schedule'!$E$5:$E$29,\"Yes\",'Client Schedule'!$I$5:$I$29,FALSE)", "0", "eq", "#,##0", "Template only when sent on time."),
        ("Template eligible <= limit", "=COUNTIF('Client Schedule'!$J$5:$J$29,TRUE)", f"=Inputs!$C${IN['template_limit']}", "le", "#,##0", "Only eligible clients receive 6%."),
        ("Contractor count <= limit", f"=Inputs!$C${IN['contractor_count']}", f"=Inputs!$C${IN['contractor_limit']}", "le", "#,##0", "Contractor availability."),
        ("Contractor cost on Sundays = 0", f"=SUMIFS('Daily Model'!${DM['contractor_cost']}$5:${DM['contractor_cost']}$50,'Daily Model'!${DM['workday']}$5:${DM['workday']}$50,0)", "0", "eq", "#,##0", "No Sunday cost."),
        ("Sunday capacity = 0", f"=SUMIFS('Daily Model'!${DM['total_capacity']}$5:${DM['total_capacity']}$50,'Daily Model'!${DM['workday']}$5:${DM['workday']}$50,0)", "0", "eq", "#,##0", "Sunday is not an ops day."),
        ("Automation go-live after day 10", f'=IF(Inputs!$C${IN["automation_enabled"]}="Yes",IF(Inputs!$C${IN["automation_go_live"]}>Inputs!$C${IN["automation_day10"]},"YES","NO"),"YES")', "YES", "eq_text", None, "Build and go-live convention."),
        ("FIFO ledger total = processed total", f"=ABS(SUM('FIFO Ledger'!{ledger_total_col}{ledger_first}:{ledger_total_col}{ledger_last})-SUM('Daily Model'!${DM['processed']}$5:${DM['processed']}$50))", "0", "eq", "#,##0.0", "Cohort allocation reconciles to daily processed."),
        ("No cohort processed more than its count", f"=MAX(0,MAX('FIFO Ledger'!{ledger_total_col}{ledger_first}:{ledger_total_col}{ledger_last}-'FIFO Ledger'!$G${ledger_first}:$G${ledger_last}))", "0", "eq", "#,##0.0", "Cohort cannot over-process."),
        ("Last safe upload input matches calculation", f"=ABS(Inputs!$C${IN['last_safe_upload']}-Inputs!$C${IN['last_safe_upload_calc']})", "0", "eq", "#,##0.0", "U3 diagnostic input consistency."),
    ]

    r = 5
    for i, (name, actual, expected, op, fmt, note) in enumerate(checks, start=1):
        ws.cell(row=r, column=1, value=i)
        ws.cell(row=r, column=2, value=name)
        ws.cell(row=r, column=3, value=actual)
        ws.cell(row=r, column=4, value=expected)
        if fmt:
            ws.cell(row=r, column=3).number_format = fmt
            ws.cell(row=r, column=4).number_format = fmt
        if op == "eq":
            status = f'=IF(ABS($C{r}-$D{r})<=0.5,"PASS","FAIL")'
        elif op == "eq_text":
            status = f'=IF($C{r}=$D{r},"PASS","FAIL")'
        elif op == "le":
            status = f'=IF($C{r}<=$D{r}+0.0001,"PASS","FAIL")'
        else:
            status = f'=IF($C{r}>=$D{r}-0.0001,"PASS","FAIL")'
        ws.cell(row=r, column=5, value=status)
        ws.cell(row=r, column=6, value=note)
        for col in range(1, 7):
            style_body(ws.cell(row=r, column=col), wrap=(col in {2, 6}))
        ws.conditional_formatting.add(f"E{r}", FormulaRule(formula=[f'$E{r}="PASS"'], fill=PASS_FILL, font=Font(color=DARK_GREEN, bold=True)))
        ws.conditional_formatting.add(f"E{r}", FormulaRule(formula=[f'$E{r}="FAIL"'], fill=FAIL_FILL, font=Font(color=DARK_RED, bold=True)))
        r += 1

    top = r + 1
    ws.cell(row=top, column=1, value="OVERALL STATUS")
    ws.merge_cells(start_row=top, start_column=1, end_row=top, end_column=4)
    ws.cell(row=top, column=1).font = Font(bold=True, size=12)
    ws.cell(row=top, column=1).fill = SECTION_FILL
    ws.cell(row=top, column=1).border = BORDER
    status_cell = ws.cell(row=top, column=5, value=f'=IF(COUNTIF($E$5:$E${r - 1},"FAIL")=0,"PASS","FAIL")')
    status_cell.font = Font(bold=True, size=12)
    status_cell.fill = PASS_FILL
    status_cell.border = BORDER
    ws.conditional_formatting.add(f"E{top}", FormulaRule(formula=[f'$E{top}="PASS"'], fill=PASS_FILL, font=Font(color=DARK_GREEN, bold=True)))
    ws.conditional_formatting.add(f"E{top}", FormulaRule(formula=[f'$E{top}="FAIL"'], fill=FAIL_FILL, font=Font(color=DARK_RED, bold=True)))
    for col, width in {"A": 6, "B": 46, "C": 18, "D": 20, "E": 12, "F": 46}.items():
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A5"
    ws.sheet_view.showGridLines = False
    return ws


def scenario_log_rows():
    ids = ["Client A", "Client B", "Client C", "Client R", "Client W"]
    templates, sends = with_template(ids)
    scenarios = [
        ("Baseline", Params(scenario_name="Baseline")),
        ("Contractor-only", Params(scenario_name="Contractor-only", contractor_count=10, contractor_decision_date=date(2027, 3, 6))),
        ("HR-template-only", Params(scenario_name="HR-template-only", template_clients=templates, template_send_dates=sends)),
        ("Automation-only", Params(scenario_name="Automation-only", automation_enabled=True, automation_request_date=date(2027, 2, 15))),
        ("Combined recommended", Params(scenario_name="Combined recommended", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends)),
        ("Combined without automation", Params(scenario_name="Combined without automation", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=False, automation_request_date=None, template_clients=templates, template_send_dates=sends)),
        ("Combined - decision 5 days later", Params(scenario_name="Combined - decision 5 days later", contractor_count=8, contractor_decision_date=date(2027, 3, 11), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends)),
        ("Combined - 27 Mar alternative", Params(scenario_name="Combined - 27 Mar alternative", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends, ecard_cutoff=date(2027, 4, 1))),
        ("Combined - 7 working-day template lead", Params(scenario_name="Combined - 7 working-day template lead", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends, template_lead_basis="Working")),
        ("Combined - cost end 30 Mar", Params(scenario_name="Combined - cost end 30 Mar", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends, contractor_cost_end=date(2027, 3, 30))),
        ("Combined - absolute 450 ramp", Params(scenario_name="Combined - absolute 450 ramp", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends, automation_absolute_450=True)),
        ("Combined - re-error sensitivity", Params(scenario_name="Combined - re-error sensitivity", contractor_count=8, contractor_decision_date=date(2027, 3, 6), automation_enabled=True, automation_request_date=date(2027, 2, 15), template_clients=templates, template_send_dates=sends, re_error=True, max_correction_loops=2)),
    ]
    out = []
    for label, p in scenarios:
        s = run_model(p)["summary"]
        out.append(
            {
                "scenario": label,
                "contractor_count": p.contractor_count,
                "decision_date": p.contractor_decision_date,
                "template_clients": ", ".join(s["template_clients"]) if s["template_clients"] else "None",
                "automation_request": p.automation_request_date if p.automation_enabled else None,
                "automation_go_live": s["automation_go_live"],
                "ecards": s["ecards_by_cutoff"],
                "misses": s["remaining_by_cutoff"],
                "deadline_met": s["deadline_met"],
                "cost": s["contractor_cost"],
                "peak_backlog": s["peak_backlog"],
                "peak_backlog_date": s["peak_backlog_date"],
                "last_upload": s["last_upload"],
            }
        )
    return out


def main():
    wb = Workbook()
    wb.remove(wb.active)
    inputs_ws, IN = build_inputs(wb)
    build_client_schedule(wb, IN)
    daily_ws, DM = build_daily_model(wb, IN)
    ledger_ws, day_cols, total_col, ledger_first, ledger_last = build_fifo_ledger(wb, DM)
    build_results(wb, IN, DM, scenario_log_rows())
    build_checks(wb, IN, DM, day_cols, total_col, ledger_first, ledger_last)
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"
    wb.properties.title = "Nova Benefits Renewal Rush 45K - Capacity Model"
    wb.properties.creator = "Nova Benefits assignment"
    wb.properties.description = "Formula-driven capacity model with FIFO cohort ledger, scenarios, and checks."
    wb.active = wb.sheetnames.index("Results")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
