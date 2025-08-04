
import pandas as pd

# Load the dataset
df = pd.read_csv('netflix_titles.csv')

# Display initial info
print("Initial shape:", df.shape)
print("Initial missing values:\n", df.isnull().sum())

# 1. Drop duplicate rows
df.drop_duplicates(inplace=True)

# 2. Handle missing values (drop rows with too many missing values)
df.dropna(subset=['title', 'date_added', 'release_year'], inplace=True)

# 3. Convert 'date_added' to datetime format
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# 4. Standardize column names (lowercase, underscores)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# 5. Strip and lowercase text columns
text_cols = ['title', 'director', 'cast', 'country', 'rating', 'listed_in', 'description']
for col in text_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.lower()

# 6. Ensure 'release_year' is of integer type
df['release_year'] = df['release_year'].astype(int)

# Save cleaned dataset
df.to_csv('netflix_cleaned.csv', index=False)
print("Cleaned data saved to 'netflix_cleaned.csv'")
