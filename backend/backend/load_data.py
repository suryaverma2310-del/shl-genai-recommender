import pandas as pd

# Load the provided dataset using absolute path
file_path = r"D:\Gen_AI Dataset.xlsx"

df = pd.read_excel(file_path)

print("Total assessments:", len(df))
print(df.head())