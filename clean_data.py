
import pandas as pd

# 1. Load dataset
file_path = r"C:\Users\keert\OneDrive\Documents\Desktop\internship\hospital_records_2021_2024_with_bills.csv"

df = pd.read_csv(file_path)

# 2. Clean column names
df.columns = df.columns.str.strip()
df.columns = (
    df.columns.str.lower()
    .str.replace(" ", "_")
    .str.replace("'", "", regex=False)
)

# 3. Convert date columns
date_columns = ["date_of_birth", "admit_date", "discharge_date"]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        format="mixed",
        errors="coerce"
    )

# 4. Calculate age at admission
df["age_at_admission"] = (
    df["admit_date"].dt.year - df["date_of_birth"].dt.year
)

birthday_not_reached = (
    (df["admit_date"].dt.month < df["date_of_birth"].dt.month) |
    (
        (df["admit_date"].dt.month == df["date_of_birth"].dt.month) &
        (df["admit_date"].dt.day < df["date_of_birth"].dt.day)
    )
)

df.loc[birthday_not_reached, "age_at_admission"] -= 1

# 5. Calculate length of stay
df["length_of_stay"] = (
    df["discharge_date"] - df["admit_date"]
).dt.days

# 6. Count invalid records
invalid_age_count = (df["age_at_admission"] < 0).sum()

print("Invalid age records:", invalid_age_count)

# 7. Remove invalid age records
df = df[df["age_at_admission"] >= 0].copy()

# 8. Remove unnecessary personal information
df = df.drop(
    columns=["name", "doctors_notes"],
    errors="ignore"
)

# 9. Final data quality report
print("\n========== FINAL DATA REPORT ==========")
print("Removed invalid records:", invalid_age_count)
print("Remaining records:", len(df))
print("Negative age records:", (df["age_at_admission"] < 0).sum())
print("Negative stay records:", (df["length_of_stay"] < 0).sum())
print("Missing values:")
print(df.isnull().sum())

# 10. Save final cleaned dataset
df.to_csv("hospital_cleaned.csv", index=False)

print("\nCLEANING COMPLETED SUCCESSFULLY!")
print("Final dataset saved as hospital_cleaned.csv")
print("Final dataset shape:", df.shape)

