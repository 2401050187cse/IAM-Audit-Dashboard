import pandas as pd

# Huge File Path
file_path = r"D:\IAM_Audit_Project\Data\System_Access_Logs.csv"

# Required IAM columns
columns_needed = [
    "Login Timestamp",
    "User ID",
    "IP Address",
    "Country",
    "Device Type",
    "Login Successful"
]

print("Reading huge dataset safely...")

# Read limited optimized rows
df = pd.read_csv(
    file_path,
    usecols=columns_needed,
    nrows=500000
)

# Rename columns professionally
df.columns = [
    "Login_Time",
    "Emp_ID",
    "IP_Address",
    "Country",
    "Device_Type",
    "Login_Status"
]

# Convert login status
df["Login_Status"] = df["Login_Status"].replace({
    True: "Success",
    False: "Failed"
})

# Save optimized dataset
output_path = r"D:\IAM_Audit_Project\Output\Optimized_Access_Logs.csv"

df.to_csv(output_path, index=False)

print("\nOptimized IAM dataset created successfully!")
print("\nDataset Shape:")
print(df.shape)

print("\nSample Data:")
print(df.head())