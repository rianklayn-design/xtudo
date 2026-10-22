import os
import pandas as pd

files = os.listdir('.')
print("Files:", files)

# Find the csv file
csv_file = [f for f in files if f.endswith('.csv')][0]
print("CSV File name:", csv_file)

df = pd.read_csv(csv_file)
print("--- HEAD ---")
print(df.head(5))
print("--- TAIL ---")
print(df.tail(5))