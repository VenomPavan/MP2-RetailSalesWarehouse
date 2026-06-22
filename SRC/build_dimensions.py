def build_customer_dim(df):

    dim_customer = (
        df[
            [
                "Customer ID",
                "Customer Name",
                "Segment"
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    return dim_customer


def build_product_dim(df):

    dim_product = (
        df[
            [
                "Product ID",
                "Product Name",
                "Category",
                "Sub-Category"
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    return dim_product


def build_location_dim(df):

    dim_location = (
        df[
            [
                "City",
                "State",
                "Country/Region",
                "Postal Code",
                "Region"
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    return dim_location

def build_date_dim(df):

    dim_date = df[["Order Date"]].drop_duplicates()

    dim_date["Year"] = dim_date["Order Date"].dt.year
    dim_date["Month"] = dim_date["Order Date"].dt.month
    dim_date["Day"] = dim_date["Order Date"].dt.day

    return dim_date