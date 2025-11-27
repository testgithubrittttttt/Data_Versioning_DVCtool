import pandas as pd     # Import pandas library for creating and handling DataFrames
import os               # Import os library to work with directories and file paths

# Create a sample dictionary with column names as keys and lists of values as rows
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],   # Column 1 with names
    'Age': [25, 30, 35],                   # Column 2 with ages
    'City': ['New York', 'Los Angeles', 'Chicago']  # Column 3 with cities
}

# Convert the dictionary into a pandas DataFrame (a tabular data structure)
df = pd.DataFrame(data)

# Create a new dictionary representing a new row to add (Version 2 row)
new_row_loc = {'Name': 'GF1', 'Age': 20, 'City': 'City1'}
df.loc[len(df.index)] = new_row_loc     # Add new row at next index position using .loc

# Create another new row (Version 3 row)
new_row_loc2 = {'Name': 'GF2', 'Age': 30, 'City': 'City2'}
df.loc[len(df.index)] = new_row_loc2    # Add second new row

# Create another new row (Version 3 row)
new_row_loc3 = {'Name': 'GF1', 'Age': 22, 'City': 'LDH'}
df.loc[len(df.index)] = new_row_loc3    # Add third new row

# Create directory 'data' if it does not already exist
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

# Build the full file path for saving the CSV file
file_path = os.path.join(data_dir, 'sample_data.csv')

# Save the DataFrame to a CSV file without DataFrame index
df.to_csv(file_path, index=False)

# Print confirmation message
print(f"CSV file saved to {file_path}")
