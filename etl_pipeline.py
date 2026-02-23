import pandas as pd

# Load data
df = pd.read_csv("claims.csv")

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df = df.fillna(0)

# Create cost category
df["cost_category"] = df["claim_amount"].apply(
    lambda x: "High" if x > 10000 else "Low"
)

# Save cleaned data
df.to_csv("cleaned_claims.csv", index=False)

print("ETL Process Completed Successfully")
