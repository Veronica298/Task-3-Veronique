import pandas as pd

# Load Excel dataset
df = pd.read_excel("Dataset for Data Analytics 3.xlsx")

print("=" * 50)
print("DATASET OVERVIEW")
print("=" * 50)

print("\nNumber of rows:", len(df))
print("Number of columns:", len(df.columns))

print("\nColumns:")
print(df.columns.tolist())

# First 10 rows
print("\nFIRST 10 RECORDS")
print(df.head(10))

# Orders by Status
if "OrderStatus" in df.columns:
    print("\nORDERS BY STATUS")
    print(df["OrderStatus"].value_counts())

# Orders by Payment Method
if "PaymentMethod" in df.columns:
    print("\nORDERS BY PAYMENT METHOD")
    print(df["PaymentMethod"].value_counts())

# Revenue by Referral Source
if "ReferralSource" in df.columns and "TotalPrice" in df.columns:
    print("\nREVENUE BY REFERRAL SOURCE")

    revenue_source = (
        df.groupby("ReferralSource")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
    )

    print(revenue_source)

# Top Products
if "Product" in df.columns and "Quantity" in df.columns:
    print("\nTOP PRODUCTS")

    top_products = (
        df.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    print(top_products)

# Average Order Value
if "PaymentMethod" in df.columns and "TotalPrice" in df.columns:
    print("\nAVERAGE ORDER VALUE BY PAYMENT METHOD")

    avg_payment = (
        df.groupby("PaymentMethod")["TotalPrice"]
        .mean()
        .sort_values(ascending=False)
    )

    print(avg_payment)

# Top 10 Highest Value Orders
if "OrderID" in df.columns and "TotalPrice" in df.columns:
    print("\nTOP 10 HIGHEST VALUE ORDERS")

    top_orders = (
        df[["OrderID", "TotalPrice"]]
        .sort_values("TotalPrice", ascending=False)
        .head(10)
    )

    print(top_orders)

print("\nAnalysis Completed Successfully!")