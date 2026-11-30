
# ---Self-Refection---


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

# ---EXERCISE 4---

# ---EXERCISE 5---

# ---EXERCISE 6---

# ---EXERCISE 7---