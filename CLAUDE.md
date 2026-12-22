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
1. export.py: export clean data to CSV, Excel and SQLite (long or wide layout)
2. SQL practice: load the clean data into SQLite and write queries in a
   queries.sql file, e.g. species per pan, average cover by distance,
   quadrats with errors. Explain each query so I learn the SQL.
3. Load the same data into SQL Server Express (I'll install it).
4. join.py: link quadrats to sediment samples (99 samples, 33 blocks x 3 replicates;
   mapping to quadrats still to be confirmed)
5. README with usage instructions and an example error report

## Career goal behind this project
Building toward environmental data management roles (e.g. EQuIS-based work at
consultancies). The full workflow I'm aiming to show:
mobile form (KoBoToolbox) -> validation -> database -> analysis -> Power BI dashboard.
The validation step mirrors how EQuIS EDP checks data before loading.