from pathlib import Path
from openpyxl import load_workbook

folder = Path("raw_data")

for file in folder.glob("*.xlsx"):
    print("\n" + "=" * 65)
    print("FILE:", file.name)

    workbook = load_workbook(file, data_only=True)

    print("WORKSHEETS:", workbook.sheetnames)

    for sheet in workbook.worksheets:
        print("\nSHEET:", sheet.title)
        print("ROWS:", sheet.max_row)
        print("COLUMNS:", sheet.max_column)

        for row in sheet.iter_rows(
            min_row=1,
            max_row=min(8, sheet.max_row),
            max_col=min(12, sheet.max_column),
            values_only=True
        ):
            print(row)

    workbook.close()
