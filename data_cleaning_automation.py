import pandas as pd
import xlwings as xw
import os
import argparse
import sys

# -------------------------------
# Utility Functions
# -------------------------------

def column_picker(prompt, df):
    """Show numbered list of columns and let user pick by number(s)."""
    print(prompt)
    for i, col in enumerate(df.columns, start=1):
        print(f"{i}: {col}")
    arr = set()  # prevent duplicates
    while True:
        choice = input("Enter column number(s) separated by commas (or type 'done' to finish): ")
        if choice.lower() == "done":
            break
        try:
            nums = [int(x.strip()) for x in choice.split(",")]
            for n in nums:
                if 1 <= n <= len(df.columns):
                    arr.add(df.columns[n-1])
                else:
                    print(f"❌ Invalid number {n}. Please choose between 1 and {len(df.columns)}.")
        except ValueError:
            print("❌ Invalid input. Please enter numbers only.")
    return list(arr)

def excel_to_csv_first_sheet(excel_path):
    """Convert Excel first sheet to CSV using xlwings."""
    try:
        app = xw.App(visible=False)
        wb = app.books.open(excel_path)
        sheet = wb.sheets[0]
        csv_path = os.path.splitext(excel_path)[0] + ".csv"
        sheet.api.SaveAs(csv_path, FileFormat=6)  # 6 = CSV
        wb.close()
        app.quit()
        return csv_path
    except Exception as e:
        print(f"❌ Error converting Excel: {e}")
        sys.exit(1)

def clean_chunk(df, sort_cols=None, dup_cols=None, na_cols=None):
    """Apply cleaning operations to a chunk of data."""
    if sort_cols:
        df = df.sort_values(by=sort_cols, ascending=True)
    if dup_cols:
        df = df.drop_duplicates(subset=dup_cols, inplace=False)
    if na_cols:
        df = df.dropna(subset=na_cols)
    return df

def load_excel_file(path_file, mode="xlwings"):
    """Load Excel file depending on chosen mode."""
    if mode == "xlwings":
        app = xw.App(visible=False)
        wb = app.books.open(path_file)
        sheets = [s.name for s in wb.sheets]
        print("Available sheets:", sheets)
        while True:
            sheet_name = input("Enter the sheet name you want to clean: ")
            if sheet_name in sheets:
                sheet = wb.sheets[sheet_name]
                data = sheet.range("A1").expand().value
                wb.close()
                app.quit()
                return pd.DataFrame(data[1:], columns=data[0])
            else:
                print(f"❌ Sheet '{sheet_name}' not found. Please choose from: {sheets}")
    else:  # lightweight mode
        try:
            sheets = pd.ExcelFile(path_file).sheet_names
            print("Available sheets:", sheets)
            sheet_name = input("Enter the sheet name you want to clean: ")
            if sheet_name not in sheets:
                print(f"❌ Sheet '{sheet_name}' not found. Defaulting to first sheet.")
                sheet_name = sheets[0]
            return pd.read_excel(path_file, sheet_name=sheet_name)
        except Exception as e:
            print(f"❌ Error reading Excel file: {e}")
            sys.exit(1)

# -------------------------------
# Main Cleaning Logic
# -------------------------------

def process_file(path_file, large_mode=False, excel_mode="lightweight"):
    """Load and clean file interactively or in chunks."""
    # Detect file type
    if path_file.lower().endswith((".xls", ".xlsx")):
        choice = input("Do you want to convert Excel to CSV (only first sheet)? (yes/no): ")
        if choice.lower() == "yes" and excel_mode == "xlwings":
            csv_path = excel_to_csv_first_sheet(path_file)
            print(f"✅ Excel first sheet converted and saved as {csv_path}")
            df = pd.read_csv(csv_path, header=0)
            path_file = csv_path
        else:
            df = load_excel_file(path_file, mode=excel_mode)
    else:
        try:
            df = pd.read_csv(path_file, header=0)
        except FileNotFoundError:
            print("❌ File not found. Please check the path.")
            sys.exit(1)

    # Large file mode
    if large_mode and path_file.lower().endswith(".csv"):
        save_path = input("Enter the full path and filename to save cleaned file: ")
        if not save_path.strip():
            save_path = os.path.splitext(path_file)[0] + "_cleaned.csv"

        sort_cols = [c.strip() for c in input("Enter column(s) to sort by (comma separated, or leave blank): ").split(",") if c.strip()]
        dup_cols = [c.strip() for c in input("Enter column(s) to drop duplicates (comma separated, or leave blank): ").split(",") if c.strip()]
        na_cols = [c.strip() for c in input("Enter column(s) to drop missing values (comma separated, or leave blank): ").split(",") if c.strip()]

        chunksize = 100000
        first = True
        for chunk in pd.read_csv(path_file, chunksize=chunksize):
            cleaned = clean_chunk(chunk, sort_cols, dup_cols, na_cols)
            mode = "w" if first else "a"
            cleaned.to_csv(save_path, index=False, mode=mode, header=first)
            first = False

        print(f"✅ Cleaned file saved as {save_path}")
        return

    # Normal mode
    # Sorting
    columns = column_picker("\nEnter column(s) to sort by", df)
    if columns:
        df = df.sort_values(by=columns, ascending=True)

    # Drop duplicates
    print("This removes the rows with duplicates")
    columns = column_picker("\nEnter column(s) to check for duplicates", df)
    if columns:
        df = df.drop_duplicates(subset=columns, inplace=False)

    # Drop missing values
    print("This removes the rows with missing values in the specified column(s)")
    columns = column_picker("\nEnter column(s) to check for missing values", df)
    if columns:
        df = df.dropna(subset=columns)

    # Split datetime
    split_choice = input("Do you want to split a datetime column into Date and Time? (yes/no): ")
    if split_choice.lower() == "yes":
        datetime_col = input("Enter the exact datetime column name: ")
        if datetime_col in df.columns:
            df[datetime_col] = pd.to_datetime(df[datetime_col], errors="coerce")
            invalid_count = df[datetime_col].isna().sum()
            if invalid_count > 0:
                print(f"⚠️ Warning: {invalid_count} rows could not be parsed as datetime.")
            df["Date"] = df[datetime_col].dt.date
            df["Time"] = df[datetime_col].dt.time
            print(f"✅ Column '{datetime_col}' split into 'Date' and 'Time'")
        else:
            print(f"❌ Column '{datetime_col}' not found.")

    # Remove duplicates by time window
    time_choice = input("Do you want to remove duplicates by time window (e.g., 30min, 1h, 24h)? (yes/no): ")
    if time_choice.lower() == "yes":
        group_cols = column_picker("Enter column(s) to group by (e.g., Name, Product)", df)
        time_col = input("Enter the exact datetime column name: ")
        if time_col in df.columns:
            df[time_col] = pd.to_datetime(df[time_col], errors="coerce")
            window = input("Enter time window (e.g., '30min', '1h', '24h'): ")
            df = df.sort_values(by=group_cols + [time_col])
            df = df.groupby(group_cols).apply(
                lambda g: g.loc[g[time_col].diff().gt(pd.Timedelta(window)) | g[time_col].diff().isna()]
            ).reset_index(drop=True)
            print(f"✅ Duplicates removed within {window} for groups {group_cols}")
        else:
            print(f"❌ Column '{time_col}' not found.")

    # Save option
    save_choice = input("Do you want to save the cleaned file? (yes/no): ")
    if save_choice.lower() == "yes":
        save_path = input("Enter the full path and filename to save (e.g. cleaned.csv or cleaned.xlsx): ")
        if not save_path.strip():
            save_path = path_file
        if save_path.lower().endswith(".xlsx"):
            df.to_excel(save_path, index=False)
        else:
            df.to_csv(save_path, index=False)
        print(f"\n✅ The cleaned file has been saved in {os.path.abspath(save_path)}")

# -------------------------------
# CLI Entry Point
# -------------------------------
def main():
    parser = argparse.ArgumentParser(description="Interactive CSV/Excel cleaning tool")
    parser.add_argument("path_file", nargs="?", help="Path to the data file (CSV or Excel)")
    parser.add_argument("--large", action="store_true", help="Enable large file mode (chunked processing)")
    args = parser.parse_args()

    # If no file path was given, ask the user
    if not args.path_file:
        args.path_file = input("Enter the full path to the file you want to clean: ").strip()
        if not args.path_file:
            print("❌ No file path provided. Exiting.")
            sys.exit(1)

    # Ask user which mode to use
    mode_choice = input(
        "Choose Excel mode: 'xlwings' (requires Excel installed) or 'lightweight' (pandas/openpyxl): "
    ).strip().lower()
    if mode_choice not in ["xlwings", "lightweight"]:
        print("❌ Invalid choice. Defaulting to lightweight mode.")
        mode_choice = "lightweight"

    process_file(args.path_file, large_mode=args.large, excel_mode=mode_choice)


if __name__ == "__main__":
    main()