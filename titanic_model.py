import pandas as pd

# Load the Titanic dataset
df = pd.read_csv("data/titanic.csv")

# Display the first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display column names
print("\nColumns in the dataset:")
print(df.columns)