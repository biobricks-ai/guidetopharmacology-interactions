import pandas as pd
import os
import json

def test_brick():
    brick_path = "brick/data.parquet"
    if not os.path.exists(brick_path):
        print(f"Error: {brick_path} not found.")
        exit(1)
    
    try:
        df = pd.read_parquet(brick_path)
        print(f"Read {len(df)} rows from {brick_path}")
        if len(df) == 0:
            print("Error: DataFrame is empty.")
            exit(1)
    except Exception as e:
        print(f"Error reading parquet: {e}")
        exit(1)

    required_metadata = [
        ".bb/brick.jsonld",
        ".bb/provenance.jsonld",
        ".bb/datapackage.json"
    ]
    
    for f in required_metadata:
        if not os.path.exists(f):
            print(f"Error: Metadata file {f} missing.")
            exit(1)
        # Validate JSON
        try:
            with open(f, 'r') as jf:
                json.load(jf)
        except Exception as e:
            print(f"Error parsing JSON in {f}: {e}")
            exit(1)

    print("Brick validation passed.")

if __name__ == "__main__":
    test_brick()
