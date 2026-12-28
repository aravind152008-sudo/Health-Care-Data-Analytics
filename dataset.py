
import pandas as pd

# Load your dataset
file_path = "C:/Users/keert/OneDrive/Documents/Desktop/internship/hospital_records_2021_2024_with_bills.csv"

df = pd.read_csv(file_path)

# Display first 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Total records and columns
print("\nDATASET SHAPE")
print(df.shape)
