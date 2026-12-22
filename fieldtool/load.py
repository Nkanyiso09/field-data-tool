from pathlib import Path
import pandas as pd

def load_field_files(folder):
    """Read every CSV and Excel file in a folder and combine them into one table."""
    frames = []
    for path in sorted(Path(folder).iterdir()):
        if path.suffix.lower() == ".csv":
            df = pd.read_csv(path)
        elif path.suffix.lower() in (".xlsx", ".xls"):
            df = pd.read_excel(path)
        else:
            continue  # skip anything that isn't a data file, like .gitkeep
        # make column names consistent: "Cover %" -> "cover_%"
        df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
        df["source_file"] = path.name  # remember where each row came from
        df["source_row"] = df.index + 2  # line number in the original file (line 1 is the header)
        frames.append(df)
    if not frames:
        raise FileNotFoundError(f"No CSV or Excel files found in {folder}")
    return pd.concat(frames, ignore_index=True)