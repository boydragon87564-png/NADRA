
import pandas as pd

# Read our CSV file
data = pd.read_csv("data/centres.csv")

# Display all records
print(data)

# Display total number of records
print("\nTotal records:", len(data))
