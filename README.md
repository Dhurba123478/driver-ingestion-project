# Driver Ingestion Project

This project ingests multiple daily driver CSV files and combines them into a single master CSV for analysis.

## Features
- Reads multiple CSV files from `data/raw/`
- Cleans data (removes missing or invalid rows)
- Adds a `source_file` column to track the origin of each row
- Saves the final combined CSV to `data/processed/driver_combined.csv`
- Generates a simple summary of total orders per driver

## Tools & Technologies
- Python 3
- pandas
- Git & GitHub (for version control)

## How to Run
1. Place driver CSV files in `data/raw/`
2. Run the Python script: `scripts/02_driver_ingest.py`
3. The combined CSV will appear in `data/processed/`
4. The console prints a summary of total orders per driver

## Example Output
| driver_id | date       | orders_delivered | hours_worked | rating | source_file          |
|-----------|------------|----------------|--------------|--------|--------------------|
| D001      | 2025-09-01 | 20             | 8            | 4.9    | driver_20250901.csv |
| D002      | 2025-09-01 | 18             | 7            | 4.8    | driver_20250901.csv |
| D003      | 2025-09-01 | 15             | 6            | 4.7    | driver_20250901.csv |
| D001      | 2025-09-02 | 22             | 8            | 4.9    | driver_20250902.csv |
| D002      | 2025-09-02 | 20             | 7            | 4.8    | driver_20250902.csv |