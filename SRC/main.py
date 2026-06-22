from extract import extract
from build_dimensions import *
from build_fact_table import *

df = extract()

dim_customer = build_customer_dim(df)
dim_product = build_product_dim(df)
dim_location = build_location_dim(df)
dim_date = build_date_dim(df)
fact_sales = build_fact_sales(df)

# Save warehouse tables

dim_customer.to_csv("../Output/dim_customer.csv", index=False)
dim_product.to_csv("../Output/dim_product.csv", index=False)
dim_location.to_csv("../Output/dim_location.csv", index=False)
dim_date.to_csv("../Output/dim_date.csv", index=False)
fact_sales.to_csv("../Output/fact_sales.csv", index=False)

print("Customer Dimension")
print(dim_customer.head())

print("\nProduct Dimension")
print(dim_product.head())

print("\nLocation Dimension")
print(dim_location.head())

print("\nDate Dimension")
print(dim_date.head())

print("\nFact Sales")
print(fact_sales.head())

print("\nWarehouse Files Created Successfully")

print("Customer Rows:", len(dim_customer))
print("Product Rows:", len(dim_product))
print("Location Rows:", len(dim_location))
print("Date Rows:", len(dim_date))
print("Fact Sales Rows:", len(fact_sales))