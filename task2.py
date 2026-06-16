import pandas as pd


print("=" * 50)
print("LOADING DATASET")
print("=" * 50)


df = pd.read_excel("data/Superstore_Sales_Dashboard.xlsx")


print("\nDATASET INFORMATION")
print("-" * 50)
df.info()

print("\nDataset Shape:")
print(df.shape)


print("\nMISSING VALUES")
print("-" * 50)
print(df.isnull().sum())


print("\nDUPLICATE RECORDS")
print("-" * 50)

duplicate_count = df.duplicated().sum()
print(f"Duplicates Found: {duplicate_count}")


df = df.drop_duplicates()


print("\nCONVERTING DATE COLUMNS")
print("-" * 50)

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("Date columns converted successfully.")


print("\nFINAL DATA QUALITY CHECK")
print("-" * 50)

print(f"Dataset Shape: {df.shape}")

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicates:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

output_file = "data/cleaned_superstore.csv"
df.to_csv(output_file, index=False)

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 50)
print(f"Cleaned dataset saved as: {output_file}")