import pandas as pd
from fieldtool.load import load_field_files
from fieldtool.validate import validate

data = load_field_files("data/raw")
species_list = pd.read_csv("data/reference/species_list.csv")["species"].tolist()

problems = validate(data, species_list)

if problems.empty:
    print("No problems found.")
else:
    print(f"{len(problems)} problem(s) found:")
    print(problems.to_string(index=False))
    problems.to_csv("output/error_report.csv", index=False)
    print("Saved to output/error_report.csv")