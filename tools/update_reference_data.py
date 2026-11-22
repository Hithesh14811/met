"""Re-extract the Jammu R&R Met reference tables from the Excel workbook and
inject them into met-telegram-calculator.html (between the DATA markers).

Usage:
    python tools/update_reference_data.py ["D:\\Jammu Extract Printout.xlsx"]

Workbook layout (identical on every month sheet):
  * Rows 8/20/32  : Table A header (TF + 33 time columns, 15-min steps)
                    block 1 = 0200..1000, block 2 = 1000..1800,
                    block 3 = 1800..2345,0000..0200 (wraps midnight)
  * Rows 9-14 etc : Table A corrections for TF 10..60
  * Rows 16-17 etc: Table B  K (baseline) and T (normal surface temp), deg F
  * Rows 47-49    : Table C (normal temps at 3000..15000 ft, layer lapse)
  * Z47:AF53      : ECW  Morning (Z..AB) / Evening (AD..AF): TF, speed, bearing
"""
import json
import re
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "met-telegram-calculator.html"
DEFAULT_XLSX_CANDIDATES = [
    Path(r"D:\Jammu Extract Printout.xlsx"),
    Path.home() / "Downloads" / "Jammu Extract Printout.xlsx",
    ROOT / "Jammu Extract Printout.xlsx",
]

MONTHS = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY",
          "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]
TFS = [10, 20, 30, 40, 50, 60]
BLOCK_HEADER_ROWS = [8, 20, 32]  # header row of each Table A block
FIRST_COL, LAST_COL = 2, 34      # B..AH


def num(v):
    return round(float(v), 6)


def time_index(hhmm):
    hh, mm = int(hhmm[:2]), int(hhmm[2:])
    assert mm % 15 == 0, hhmm
    return hh * 4 + mm // 15


def put(arr, idx, value, label):
    if arr[idx] is not None and abs(arr[idx] - value) > 1e-9:
        raise ValueError(f"{label}: conflicting values at slot {idx}: {arr[idx]} vs {value}")
    arr[idx] = value


def extract_month(ws, month_name):
    table_a = {tf: [None] * 96 for tf in TFS}
    k_row, t_row = [None] * 96, [None] * 96
    for hr in BLOCK_HEADER_ROWS:
        assert str(ws.cell(hr, 1).value).strip() == "TF", (ws.title, hr)
        times = [str(ws.cell(hr, c).value).strip().zfill(4) for c in range(FIRST_COL, LAST_COL + 1)]
        for i, tf in enumerate(TFS):
            r = hr + 1 + i
            assert int(ws.cell(r, 1).value) == tf, (ws.title, r)
            for j, t in enumerate(times):
                put(table_a[tf], time_index(t), num(ws.cell(r, FIRST_COL + j).value), f"{ws.title} A TF{tf} {t}")
        kr, tr = hr + 8, hr + 9
        assert str(ws.cell(kr, 1).value).strip() == "K" and str(ws.cell(tr, 1).value).strip() == "T", (ws.title, hr)
        for j, t in enumerate(times):
            put(k_row, time_index(t), num(ws.cell(kr, FIRST_COL + j).value), f"{ws.title} K {t}")
            put(t_row, time_index(t), num(ws.cell(tr, FIRST_COL + j).value), f"{ws.title} T {t}")
    for arr in [*table_a.values(), k_row, t_row]:
        assert None not in arr, f"{ws.title}: missing time slot"

    # Table C: normal temperatures aloft (heights in thousands of ft) + layer lapse
    heights = [int(ws.cell(47, c).value) for c in range(2, 9)]
    temps = [num(ws.cell(48, c).value) for c in range(2, 9)]
    lapse = [num(ws.cell(49, c).value) for c in range(2, 8)]

    # ECW block (columns Z..AB morning, AD..AF evening)
    assert ws["AA47"].value == "Morning" and ws["AE47"].value == "Evening", ws.title
    ecw = {"morning": {}, "evening": {}}
    for r in range(48, 54):
        tf_m, tf_e = int(ws.cell(r, 26).value), int(ws.cell(r, 30).value)
        ecw["morning"][tf_m] = [num(ws.cell(r, 27).value), num(ws.cell(r, 28).value)]
        ecw["evening"][tf_e] = [num(ws.cell(r, 31).value), num(ws.cell(r, 32).value)]
    assert sorted(ecw["morning"]) == TFS and sorted(ecw["evening"]) == TFS, ws.title

    return {
        "name": month_name.title(),
        "A": {str(tf): table_a[tf] for tf in TFS},
        "K": k_row,
        "T": t_row,
        "C": {"heights": [h * 1000 for h in heights], "temps": temps, "lapse": lapse},
        "ECW": {p: {str(tf): v for tf, v in ecw[p].items()} for p in ecw},
    }


def main():
    if len(sys.argv) > 1:
        xlsx = Path(sys.argv[1])
    else:
        xlsx = next((p for p in DEFAULT_XLSX_CANDIDATES if p.exists()), None)
        if xlsx is None:
            raise SystemExit("Workbook not found; pass its path: python tools/update_reference_data.py <file.xlsx>")
    wb = openpyxl.load_workbook(xlsx, data_only=True)
    if len(wb.worksheets) != 12:
        raise SystemExit(f"Expected 12 month sheets, found {len(wb.worksheets)}")
    months = []
    for ws, expected in zip(wb.worksheets, MONTHS):
        title = str(ws["P4"].value).strip().upper()
        assert expected.startswith(title[:3]), (ws.title, title)
        stn = re.search(r"(\d+)", str(ws["AD5"].value))
        reg = re.search(r"(\d+)", str(ws["B5"].value))
        assert stn and int(stn.group(1)) == 1200, ws.title
        assert reg and int(reg.group(1)) == 51, ws.title
        months.append(extract_month(ws, expected))

    data = {
        "station": "JAMMU",
        "region": 51,
        "stnHt": 1200,
        "source": xlsx.name,
        "months": months,
    }
    payload = json.dumps(data, separators=(",", ":"))
    block = f"// BEGIN DATA (generated by tools/update_reference_data.py)\nconst REF = {payload};\n// END DATA"

    html = HTML.read_text(encoding="utf-8")
    new_html, n = re.subn(r"// BEGIN DATA.*?// END DATA", lambda _: block, html, flags=re.S)
    if n != 1:
        raise SystemExit("DATA markers not found exactly once in the HTML file")
    HTML.write_text(new_html, encoding="utf-8")
    print(f"Injected {len(months)} months from {xlsx} into {HTML.name} ({len(payload):,} bytes of data)")


if __name__ == "__main__":
    main()
