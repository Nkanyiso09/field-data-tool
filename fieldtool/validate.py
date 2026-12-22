import difflib
import pandas as pd

REQUIRED = ["pan", "transect", "distance_m", "species", "cover_pct"]


def validate(data, species_list):
    """Check field data for common errors. Returns a table of problems found."""
    problems = []

    def flag(row_index, column, issue, suggestion=""):
        problems.append({
            "row": data.loc[row_index, "source_row"],  # real line number in the original file
            "source_file": data.loc[row_index, "source_file"],
            "column": column,
            "issue": issue,
            "suggestion": suggestion,
        })

    for i, row in data.iterrows():
        # 1. Missing values in required columns
        for col in REQUIRED:
            if pd.isna(row[col]) or str(row[col]).strip() == "":
                flag(i, col, "missing value")

        # 2. Species not on the reference list
        species = row["species"]
        if pd.notna(species) and species not in species_list:
            close = difflib.get_close_matches(species, species_list, n=1)
            flag(i, "species", f"unknown species '{species}'",
                 f"did you mean '{close[0]}'?" if close else "")

        # 3. Cover outside 0 to 100
        cover = pd.to_numeric(row["cover_pct"], errors="coerce")
        if pd.notna(cover) and not 0 <= cover <= 100:
            flag(i, "cover_pct", f"cover {cover} is outside 0 to 100")

    return pd.DataFrame(problems)