# Field Data Tool

Python tool that combines field vegetation survey files, checks them for errors,
joins them to sediment data, and exports clean datasets.

## About me
Nkanyiso Gamede, Botany honours student. I'm building this as a portfolio project
for software/business analysis graduate programmes, so I need to understand every line.
- Explain each change before making it, in plain language.
- Keep changes small, one feature per commit.
- Windows PC: run Python with `py`, not `python`.

## Structure
- fieldtool/load.py: reads all CSV/Excel files in data/raw, adds source_file and source_row
- fieldtool/validate.py: flags missing values, unknown species (with spelling suggestion),
  cover outside 0-100, duplicate species per quadrat, total cover per quadrat over 100%
- main.py: runs load + validate, saves output/error_report.csv
- data/reference/species_list.csv: valid species names

## Data format
Long format: date, recorder, pan, transect, distance_m, species, cover_pct, notes.
A quadrat = pan + transect + distance_m. Total cover per quadrat cannot exceed 100%.

## Next steps
1. join.py: link quadrats to sediment samples (99 samples, 33 blocks x 3 replicates;
   mapping to quadrats still to be confirmed)
2. export.py: CSV, Excel and SQLite, long or wide layout
3. README with usage instructions and an example error report