import json
from datetime import datetime

def extract_data():
    """Simulates extracting raw data from a source like an API or Blob Storage."""
    print("Step 1: Extracting raw data...")
    raw_json_data = """
    [
        {"product_id": "A123", "sale_price": 15.99, "quantity": 2, "region": "North"},
        {"product_id": "B456", "sale_price": 200.00, "quantity": 1, "region": "south"},
        {"product_id": "C789", "sale_price": null, "quantity": 5, "region": "West"},
        {"product_id": "A123", "sale_price": 15.99, "quantity": 3, "region": "NORTH"}
    ]
    """
    return json.loads(raw_json_data)

def transform_data(data):
    """Simulates transforming and cleaning the data."""
    print("Step 2: Transforming data...")
    transformed_records = []
    for record in data:
        # Skip records with missing prices
        if record.get("sale_price") is None:
            print(f"  - Skipping record for product {record['product_id']} due to missing price.")
            continue

        # Clean and standardize data
        record['region'] = record['region'].upper()
        
        # Enrich the data with new calculations
        record['total_sale'] = record['sale_price'] * record['quantity']
        
        # Add a processing timestamp
        record['processed_at'] = datetime.now().isoformat()
        
        transformed_records.append(record)
    
    print(f"  - Successfully transformed {len(transformed_records)} records.")
    return transformed_records

def load_data(data):
    """Simulates loading the transformed data into a destination like Azure SQL."""
    print("Step 3: Loading data...")
    for record in data:
        # In a real scenario, this would be a SQL INSERT statement.
        print(f"  - Loading record for product: {record['product_id']}")
    
    print("Data loading complete.")

# Main function to run the ETL pipeline
if __name__ == "__main__":
    print("--- Starting E-Commerce Data Pipeline ---")
    extracted = extract_data()
    transformed = transform_data(extracted)
    load_data(transformed)
    print("--- Pipeline run finished successfully! ---")
