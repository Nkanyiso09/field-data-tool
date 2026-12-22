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

    # Checks 1 to 3 look at one row at a time, so they go inside the loop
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

    # Checks 4 and 5 look at the whole table, so they run ONCE, after the loop

    # 4. Duplicates: the same species recorded twice in the same quadrat
    quadrat = ["pan", "transect", "distance_m"]
    dupes = data.duplicated(subset=quadrat + ["species"], keep="first") & data["species"].notna()
    for i in data[dupes].index:
        flag(i, "species", "duplicate record for this species in this quadrat")

    # 5. Total cover per quadrat over 100%
    covers = pd.to_numeric(data["cover_pct"], errors="coerce")
    for (pan, transect, dist), group in data.groupby(quadrat):
        total = covers[group.index].sum()
        if total > 100:
            flag(group.index[0], "cover_pct",
                 f"total cover {total:g}% in {pan} {transect} at {dist} m is over 100")

    return pd.DataFrame(problems).sort_values(["source_file", "row"]) if problems else pd.DataFrame()