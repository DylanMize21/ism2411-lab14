
# ---Self-Refection---
#1 The hardest call was when i had to fill in the missing pieces and quantities with the average or just delete those rows. Before deciding I would asl the sales team for the product prices so I could fill in the exact price.
#2 I made sure all my comments explain why each step was needed for the business like deleting rows without an order ID so we can track sales, and keeping negative prices since they are customer returns—instead of just repeating what the code does.
#3 a max quantity of 9,999, which is clearly a fake placeholder number that would mess up our totals.
# ---EXERCISE 1---
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")

print("--- INITIAL INFO ---")
df.info()
print("\n--- INITIAL MISSING VALUES ---")
print(df.isnull().sum())

# ---EXERCISE 2---
df.columns = df.columns.str.lower().str.replace(" ", "_")
print("\n--- STANDARDIZED COLUMNS ---")
print(df.columns.tolist())
# ---EXERCISE 3---
print(f"\nShape before dropping missing IDs/dates: {df.shape}")

df = df.dropna(subset=["order_id", "order_date"])
for col in ["unit_price", "quantity_sold"]:
    if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].mean())

print(f"Shape after handling missing values: {df.shape}")
print(df.isnull().sum())

# ---EXERCISE 4---
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print(f"\nDates that became NaT: {df['order_date'].isnull().sum()}")
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["unit_price"] = df["unit_price"].fillna(df["unit_price"].mean())

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean()).astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\n--- UPDATED DTYPES ---")
print(df.dtypes)
# ---EXERCISE 5---
dup_count = df.duplicated().sum()
print(f"\nDuplicate rows found: {dup_count}")

if dup_count > 0:
    df = df.drop_duplicates()

print(f"Shape after removing duplicates: {df.shape}")
# ---EXERCISE 6---
print("\n--- SUMMARY STATISTICS ---")
print(df.describe())

df = df[df["quantity_sold"] != 9999]
print(f"\nShape after removing 9999 placeholder rows: {df.shape}")
# ---EXERCISE 7---
df.to_csv("data/clean_sales.csv", index=False)

check_default = pd.read_csv("data/clean_sales.csv")
print("\n--- RELOADED CSV (DEFAULT) ---")
check_default.info()

check_parsed = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("\n--- RELOADED CSV (WITH PARSE_DATES) ---")
check_parsed.info()