import pandas as pd
import random

# Number of rows requested
num_rows = 1000

# Generate dummy data
data = {
    "Display Label": [f"DE-LABEL-{i}" for i in range(1, num_rows + 1)],
    "Name": [f"Server-{i}" for i in range(1, num_rows + 1)],
    "RU ID": [f"RU-{i:03d}" for i in range(1, num_rows + 1)],
    "RU ID List": [f"RU-{i:03d}, RU-{i+1:03d}" for i in range(1, num_rows + 1)],
    "PSC ID": [f"PSC-{random.randint(1,50):02d}" for _ in range(num_rows)],
    "Marc ID": [f"MRC-{i:03d}" for i in range(1, num_rows + 1)],
    "Marc ID List": [f"MRC-{i:03d}, MRC-{i+1:03d}" for i in range(1, num_rows + 1)],
    "Customer/Company Code": [f"CUST-{i:03d}" for i in range(1, num_rows + 1)],
    "Customer/Company Code List": [f"CUST-{i:03d}, CUST-{i+1:03d}" for i in range(1, num_rows + 1)],
    "Usage": [random.choice(["Production", "Backup Storage", "Testing", "Development", "DR Site"]) for _ in range(num_rows)]
}

# Create dataframe
df = pd.DataFrame(data)

# Save to Excel file
file_path = "filemetro.xlsx"
df.to_excel(file_path, index=False)

print(f"Excel file generated: {file_path}")


