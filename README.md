# Retail Sales Data Warehouse

## Overview

Built a Retail Sales Data Warehouse using Python and Pandas.

The project transforms raw retail sales data into a Star Schema consisting of dimension tables and a fact table.

## Dataset

* Sample Superstore Dataset
* 9,994 sales records

## Architecture

Raw Excel File
→ Extract
→ Dimension Modeling
→ Fact Table Creation
→ CSV Warehouse Output

## Dimension Tables

### dim_customer

* Customer ID
* Customer Name
* Segment

### dim_product

* Product ID
* Product Name
* Category
* Sub-Category

### dim_location

* City
* State
* Country/Region
* Postal Code
* Region

### dim_date

* Order Date
* Year
* Month
* Day

## Fact Table

### fact_sales

* Order ID
* Order Date
* Customer ID
* Product ID
* Sales
* Quantity
* Discount
* Profit

## Technologies Used

* Python
* Pandas
* Data Warehousing
* Star Schema
* ETL

## Output Files

* dim_customer.csv
* dim_product.csv
* dim_location.csv
* dim_date.csv
* fact_sales.csv

## Concepts Demonstrated

* Data Modeling
* Fact vs Dimension Tables
* Star Schema Design
* Retail Analytics
* ETL Development
