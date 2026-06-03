import pandas as pd
import numpy as np
import os

def generate_messy_data(output_path="raw_data.csv"):
    """Generates a dataset with duplicates, missing values, and inconsistent formats."""
    
    data = {
        "id": [1, 2, 3, 3, 5, 6, 7, 8, 9, 10], # Duplicate ID 3
        "name": ["Alice Smith", " Bob Jones ", "Charlie Brown", "Charlie Brown", "Eve ", "Frank", "Grace", "Heidi", np.nan, "Ivan"], # Whitespace and missing
        "email": ["alice@example.com", "BOB@EXAMPLE.COM", "charlie@brown.com", "charlie@brown.com", "eve@example.net", "frank@example", "grace@example.com", "heidi.missing", "none@example.com", "ivan@example.com"], # Uppercase, duplicates, invalid formats
        "join_date": ["2023-01-01", "02/01/2023", "2023.03.01", "2023.03.01", "March 5, 2023", "2023-06-01", "07-01-2023", "2023/08/01", "2023-09-01", "2023-10-01"], # Inconsistent formats
        "salary": ["50000", "60000", "75000", "75000", "NaN", "80000", " 90000 ", "100000", "110000", "N/A"] # String numbers, missing markers
    }
    
    df = pd.DataFrame(data)
    
    # Add a completely duplicate row
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
    
    df.to_csv(output_path, index=False)
    print(f"Sample messy data generated at: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    generate_messy_data()
