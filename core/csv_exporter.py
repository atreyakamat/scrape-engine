import csv
from dataclasses import asdict, is_dataclass
from typing import List, Any

def export_to_csv(data: List[Any], file_path: str):
    if not data:
        print("No data to export.")
        return

    # Assuming all items in the list are the same dataclass type
    fieldnames = list(asdict(data[0]).keys())

    with open(file_path, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for item in data:
            row = asdict(item)
            # Convert lists to strings for CSV
            for key, value in row.items():
                if isinstance(value, list):
                    row[key] = ", ".join(value)
            writer.writerow(row)
    
    print(f"Data exported to {file_path}")
