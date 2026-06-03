from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
import datetime
import pandas as pd

class DataRecord(BaseModel):
    """Pydantic model for individual data records."""
    id: int
    name: str = Field(..., min_length=2)
    email: EmailStr
    join_date: datetime.date
    salary: float = Field(..., ge=0)

    @validator('join_date', pre=True)
    def parse_join_date(cls, v):
        if isinstance(v, str):
            return datetime.datetime.strptime(v, '%Y-%m-%d').date()
        return v

def validate_df(df: pd.DataFrame):
    """Validates each row of the DataFrame against the DataRecord model."""
    valid_records = []
    errors = []
    
    print("Starting structural validation...")
    
    for index, row in df.iterrows():
        try:
            # Convert row to dict, handling NaN
            record_dict = row.to_dict()
            # Pydantic validation
            record = DataRecord(**record_dict)
            valid_records.append(record.dict())
        except Exception as e:
            errors.append({"row_index": index, "error": str(e)})
    
    if errors:
        print(f"Validation: Found {len(errors)} records with structural errors.")
    else:
        print("Validation: All records are structurally valid.")
        
    return pd.DataFrame(valid_records), errors

if __name__ == "__main__":
    # Test with some dummy data
    test_data = [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "join_date": "2023-01-01", "salary": 50000.0},
        {"id": 2, "name": "B", "email": "invalid-email", "join_date": "2023-01-01", "salary": -10} # Should fail
    ]
    df_test = pd.DataFrame(test_data)
    valid_df, errs = validate_df(df_test)
    print("\nValid Records:")
    print(valid_df)
    print("\nErrors:")
    for err in errs:
        print(err)
