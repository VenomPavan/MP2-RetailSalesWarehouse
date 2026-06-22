def build_fact_sales(df):

    fact_sales = df[
        [
            "Order ID",
            "Order Date",
            "Customer ID",
            "Product ID",
            "Sales",
            "Quantity",
            "Discount",
            "Profit"
        ]
    ]

    return fact_sales