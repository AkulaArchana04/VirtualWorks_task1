import pandas as pd
import cleaner
import validator
import os

def run_pipeline(input_file="raw_data.csv", output_file="cleaned_data.csv"):
    """Orchestrates the data cleaning and validation pipeline."""
    
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        return

    # 1. Load Raw Data
    print(f"Loading raw data from {input_file}...")
    df_raw = pd.read_csv(input_file)
    print(f"Initial row count: {len(df_raw)}")

    # 2. Clean Data
    df_cleaned = cleaner.clean_data(df_raw)
    print(f"Row count after cleaning: {len(df_cleaned)}")

    # 3. Validate Structural Integrity
    df_final, errors = validator.validate_df(df_cleaned)
    print(f"Row count after structural validation: {len(df_final)}")

    # 4. Save Final Output
    df_final.to_csv(output_file, index=False)
    print(f"\nFinal cleaned and validated data saved to: {os.path.abspath(output_file)}")

    # 5. Summary Report
    print("\n--- Pipeline Summary ---")
    print(f"Total Rows Processed: {len(df_raw)}")
    print(f"Cleaned/Standardized: {len(df_cleaned)}")
    print(f"Structurally Valid:   {len(df_final)}")
    if errors:
        print(f"Structural Errors Found: {len(errors)}")
        # Optionally log errors to a file
        error_df = pd.DataFrame(errors)
        error_df.to_csv("validation_errors.csv", index=False)
        print("Detailed validation errors saved to: validation_errors.csv")
    
    print("\nSample Output:")
    print(df_final.head())

if __name__ == "__main__":
    run_pipeline()
