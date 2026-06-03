import pandas as pd
import numpy as np

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Applies a series of cleaning steps to the DataFrame."""
    print("Starting cleaning process...")
    
    # 1. Deduplication
    df = deduplicate(df)
    
    # 2. String Standardization
    df = standardize_strings(df, ['name', 'email'])
    
    # 3. Date Standardization
    df = standardize_dates(df, ['join_date'])
    
    # 4. Numeric Cleaning & Missing Values
    df = handle_missing_values(df)
    
    print("Cleaning process completed.")
    return df

def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    """Removes exact duplicate rows and duplicate IDs."""
    initial_count = len(df)
    # Remove exact duplicates
    df = df.drop_duplicates().reset_index(drop=True)
    # Remove duplicate IDs (keeping the first occurrence)
    df = df.drop_duplicates(subset=['id'], keep='first').reset_index(drop=True)
    print(f"Deduplication: Removed {initial_count - len(df)} duplicate entries.")
    return df

def standardize_strings(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Trims whitespace and normalizes casing for string columns."""
    for col in columns:
        if col in df.columns:
            # Trim whitespace
            df[col] = df[col].astype(str).str.strip()
            # Normalize casing for names
            if col == 'name':
                df[col] = df[col].str.title()
            # Normalize casing for emails
            if col == 'email':
                df[col] = df[col].str.lower()
    print(f"String Standardization: Cleaned columns {columns}.")
    return df

def standardize_dates(df: pd.DataFrame, date_columns: list) -> pd.DataFrame:
    """Converts various date formats to standardized ISO dates."""
    for col in date_columns:
        if col in df.columns:
            # use pandas flexible date parsing with dayfirst=False by default, 
            # but we could try to be even smarter.
            df[col] = pd.to_datetime(df[col], errors='coerce', dayfirst=False)
            # Remove rows where date could not be parsed
            df = df.dropna(subset=[col])
            df[col] = df[col].dt.strftime('%Y-%m-%d')
    print(f"Date Standardization: Cleaned columns {date_columns} and removed unparseable dates.")
    return df

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Handles NaN and placeholder strings in numeric and categorical columns."""
    # Convert placeholder strings to actual NaN
    df = df.replace(['NaN', 'N/A', 'nan', 'none', 'None', ''], np.nan)
    
    # Handle salary (convert to numeric first)
    if 'salary' in df.columns:
        df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
        # Fill missing salary with mean
        mean_salary = df['salary'].mean()
        if pd.isna(mean_salary):
            mean_salary = 0.0
        df['salary'] = df['salary'].fillna(mean_salary)
    
    # Drop rows where critical info like 'name', 'email', or 'join_date' is still missing
    # (join_date is already handled in standardize_dates, but good to double check)
    df = df.dropna(subset=['name', 'email', 'join_date'])
    
    print("Missing Values: Handled missing value markers and performed imputation/removal.")
    return df

if __name__ == "__main__":
    # Test script
    raw_df = pd.read_csv("raw_data.csv")
    cleaned_df = clean_data(raw_df)
    print("\nCleaned Data Sample:")
    print(cleaned_df.head())
