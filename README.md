# CRM Data Cleanup

This project cleans the messy employee dataset and produces an analysis-ready CSV.

## Files

- `data/Messy_Employee_dataset.csv` - source dataset
- `data/Clean_Employee_dataset.csv` - cleaned output
- `scripts/clean_employee_data.py` - reproducible cleanup script
- `scripts/employee_data_cleanup.ipynb` - notebook version of the cleanup
- `screenshots/` - optional project screenshots

## Files and folders

```text
crm-data-cleanup-2-real-data/
├── data/
│   ├── Messy_Employee_dataset.csv
│   └── Clean_Employee_dataset.csv
├── scripts/
│   ├── clean_employee_data.py
│   └── employee_data_cleanup.ipynb
├── screenshots/
└── README.md
```

## Screenshots

- [Notebook cleanup results](screenshots/Screenshot%202026-12-29%20130534.png)
- [Cleaned output preview](screenshots/Screenshot%202026-12-29%20130558.png)
- [Google Sheets cleaned-data preview](screenshots/Screenshot%202026-12-29%20131704.png)
- [Messy source-data preview](screenshots/Screenshot%202026-12-29%20132115.png)

## Run the cleanup

```powershell
python scripts/clean_employee_data.py
```

The script reads the source CSV from `data/` and writes the cleaned CSV back to `data/Clean_Employee_dataset.csv`.

## Cleanup actions

- Trims whitespace from text columns
- Splits `Department_Region` into `Department` and `Region`
- Converts join dates and adds `Join_Year`
- Preserves missing ages and adds `Age_Missing`
- Fills missing salaries with the department median and adds `Salary_Imputed`
- Drops the invalid `Phone` column
- Removes duplicate employee IDs and possible duplicates
- Standardizes `Remote_Work` as `Yes` or `No`
