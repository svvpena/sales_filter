import pandas as pd

#Save Rejected Rows
def reject_rows(df, condition, reason):
    rejected = df[condition].copy()
    rejected['reason'] = reason
    return rejected

base_dir="C:\\Users\\admin\\Documents\\VSCode\\Python\\Data Engineer\\"
df = pd.read_csv(f"{base_dir}sales_dirty.csv")
rejected_list = []

#Remove and save all with duplicate order_id
print("Data before removal:", len(df))
print("Duplicates removed:", len(df[df.duplicated('order_id', keep=False)]))
duplicates = reject_rows(df,df.duplicated('order_id', keep=False),"Duplicate Order ID")
rejected_list.append(duplicates)
df = df.drop_duplicates(subset="order_id", keep=False)
#print("Data length after removal:", len(df))

#transform initial values to standard values
text_cols = ["region", "salesperson", "product"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

#Check for mispelled regions, otherwise unknown
region_map = {
    "North": "North", "South": "South", "East": "East", "West": "West"
}
df["region"] = df["region"].map(region_map).fillna("Unknown")

#Check and correct price format
df["unit_price"] = df["unit_price"].astype(str).str.replace(",", "", regex=False).astype(float)
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["discount"] = pd.to_numeric(df["discount"], errors="coerce")

#Check and correct date format
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

#Check and fill values for null
df["quantity"] = df["quantity"].fillna(df["quantity"].median())
df["discount"] = df["discount"].fillna(0)
df["region"] = df["region"].fillna("Unknown")

#Remove and save all with null values in any colmn#
#print("Data length before removal:", len(df))
print("Null rows removed:", df.isnull().any(axis=1).sum())
null_rows = reject_rows(df,df.isnull().any(axis=1),"Null values after processing")
rejected_list.append(null_rows)
df = df.dropna()
print("Data after removal:", len(df))

#Recalculate Sales
df["total_sale"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)

#Save to target file
print(f"\nProcessed {len(df)} accepted rows.")
df.to_csv(f"{base_dir}sales_clean.csv", index=False)
df.to_parquet(f"{base_dir}sales_clean.parquet", index=False)

if rejected_list:
    all_rejected = pd.concat(rejected_list, ignore_index=True)
    all_rejected.to_csv(f"{base_dir}sales_rejected.csv", index=False)
    print(f"For review {len(all_rejected)} rejected rows.")