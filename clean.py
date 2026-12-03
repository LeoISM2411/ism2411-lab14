# Self Assesment Questions
# 1. I think that drop is the most ambiguous compared to fill or flag because it permanently removes data without the option to recover it.
# 2. Yes, I think most of the comments I wrote are pretty understandable. There are some that 
# could use a little clarification but for the most part everything I did was explained.
# 3. After running describe, the most important thing I noticed was how high the maximum quantity sold was compared to the other values. 
# I wasn't expecting to see a quantity of 9,999, which showed me that there were some errors in the original dataset.



import pandas as pd

print("---Exercise 1---")

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

# Data Quality Issues:
# 1. Unit Price is in text form not number form because of currency symbols
# 2. Order data is text, not a date. Also some values are "TBD" which means it's not decided yet.
# 3. Quantity sold is a float when it really should be an integer.

print("---Exercise 2---")

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns.tolist())

print("---Exercise 3---")

print("Shape before:", df.shape)
# The quantity_sold has some blanks so I filled them with the average. 
# Good data would be thrown away when dropping these rows.

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Every Sale needs an order_id + an order_date. If this info isn't provided then you cant tell which order it is as well as when it happened.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.isnull().sum())

print("---Exercise 4---")

df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
print("Dates that become NaT:", df["order_date"].isnull().sum())
df["unit_price"] = df["unit_price"].str.replace("$", "")
df["unit_price"] = df["unit_price"].str.replace(",", "")
df["unit_price"] = df["unit_price"].astype(float)

# Convert quantity_sold to an integer
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for Lab 15
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)


print("---Exercise 5---")

print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after dropping duplicates:", df.shape)

print("---Exercise 6---")

print(df.describe())

# Suspicious Statistics:
# 1. The max value quantity_sold is 9999. Why - This is because it is a placeholder and not an actual value.
# 2. The unit_price and revenue have negative minimums (-1775) for the price. Why - This was from a return which meant the money went back to the customers

df = df[df["quantity_sold"] != 9999]
print("Shape after removing 9999 rows:", df.shape)

print("---Exercise 7---")

df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
print(check.info())

check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(check.info())

