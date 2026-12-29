# Cleans Messy_Employee_dataset.csv and saves Clean_Employee_dataset.csv.
# Install first: pip install pandas

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
INPUT_PATH = DATA_DIR / "Messy_Employee_dataset.csv"
OUTPUT_PATH = DATA_DIR / "Clean_Employee_dataset.csv"

df = pd.read_csv(INPUT_PATH)
rows_before = len(df)
print("Rows before:", rows_before)

# 1. Trim spaces in all text columns
text_cols = df.select_dtypes(include=["object", "string"]).columns
for col in text_cols:
    df[col] = df[col].str.strip()

# 2. Split Department_Region into two columns
df[["Department", "Region"]] = df["Department_Region"].str.split("-", n=1, expand=True)
df = df.drop(columns=["Department_Region"])

# 3. Convert Join_Date to a proper date and add Join_Year
df["Join_Date"] = pd.to_datetime(df["Join_Date"], format="%m/%d/%Y")
df["Join_Year"] = df["Join_Date"].dt.year

# 4. Age: keep missing as blank, add a flag, store as whole numbers
age_missing = int(df["Age"].isna().sum())
df["Age_Missing"] = df["Age"].isna()
df["Age"] = df["Age"].astype("Int64")

# 5. Salary: fill missing with the median of the same department, add a flag
salary_missing = int(df["Salary"].isna().sum())
df["Salary_Imputed"] = df["Salary"].isna()
df["Salary"] = df["Salary"].fillna(df.groupby("Department")["Salary"].transform("median"))
df["Salary"] = df["Salary"].round(2)

# 6. Phone: every value is negative and the wrong length, so none are real numbers
valid_phone = df["Phone"].astype(str).str.fullmatch(r"\d{10}")
phones_invalid = int((~valid_phone).sum())
df = df.drop(columns=["Phone"])

# 7. Duplicates: Employee_ID is the unique key. Emails repeat because they are
# built from names, so email cannot be used to find duplicates here.
id_dups = int(df.duplicated(subset="Employee_ID").sum())
df = df.drop_duplicates(subset="Employee_ID")
possible_dups = df.duplicated(
    subset=["First_Name", "Last_Name", "Department", "Region", "Join_Date", "Salary"], keep="first"
)
possible_dups_found = int(possible_dups.sum())
df = df[~possible_dups]

# 8. Remote_Work as Yes or No
remote_work = df["Remote_Work"].astype("string").str.strip().str.lower()
df["Remote_Work"] = remote_work.map(
    {"true": "Yes", "yes": "Yes", "1": "Yes", "false": "No", "no": "No", "0": "No"}
)

df = df.reset_index(drop=True)
df.to_csv(OUTPUT_PATH, index=False)

print("Missing Age (kept blank, flagged):", age_missing)
print("Missing Salary (filled with department median):", salary_missing)
print("Invalid phone numbers (column dropped):", phones_invalid)
print("Duplicate Employee_IDs removed:", id_dups)
print("Possible duplicate rows removed:", possible_dups_found)
print("Rows after:", len(df))
print(df.head(10))
print(df.isna().sum())
