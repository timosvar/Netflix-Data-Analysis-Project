import pandas as pd

# Loading the dataset
df = pd.read_csv('data/netflix_titles.csv')

# Printing missing values per column
print("Missing values per column:")
print(df.isnull().sum())

# Filling missing values with "Unknown"
cols_fill_unknown = ['director', 'cast', 'country', 'rating', 'duration']
for col in cols_fill_unknown:
    df[col] = df[col].fillna('Unknown')

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Remove rows without date_added
df = df.dropna(subset=['date_added'])

# Check after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Save the cleaned dataframe to a new CSV file
df.to_csv('netflix_titles_clean.csv', index=False)

# Converting from CSV to Excel
df.to_excel('netflix_titles_clean.xlsx', index=False)



