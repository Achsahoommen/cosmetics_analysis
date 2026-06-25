# Cosmetics Product Analysis

## Project Overview

This project analyzes cosmetic products data to uncover insights about product pricing, ratings, brands, ingredients, and skin-type suitability. The analysis combines Python, SQL, Excel, and Power BI to perform data cleaning, exploratory data analysis (EDA), and interactive dashboard creation.

The goal is to help users understand:

* Product distribution across brands
* Price trends and segments
* Product ratings and performance
* Skin-type suitability analysis
* Top-performing cosmetic products

---

## Dataset

The dataset contains cosmetic product information including:

* Brand
* Product Name
* Price
* Rating (Rank)
* Ingredients
* Dry Skin suitability
* Oily Skin suitability
* Normal Skin suitability
* Sensitive Skin suitability
* Combination Skin suitability

---

## Technologies Used

### Python

* Pandas
* NumPy
* Matplotlib
* Seaborn

### Database

* MySQL

### Visualization

* Microsoft Excel
* Power BI

---

## Project Workflow

### 1. Data Collection

* Imported cosmetics dataset.
* Loaded data into Python for preprocessing.

### 2. Data Cleaning

* Removed duplicates.
* Handled missing values.
* Standardized column names.
* Converted data types.

### 3. Feature Engineering

Created additional columns:

#### Price Segment

* Budget
* Mid-Range
* Premium

#### Rating Category

* Low
* Medium
* High

### 4. Exploratory Data Analysis (EDA)

Analyzed:

* Brand distribution
* Price distribution
* Rating distribution
* Top-rated products
* Skin-type suitability
* Correlation between price and ratings

### 5. SQL Analysis

Created a MySQL database and performed queries such as:

* Average price by brand
* Top-rated products
* Product counts by skin type
* Price segment analysis
* Brand performance analysis

### 6. Excel Dashboard

Built dashboards including:

* KPI Cards
* Pivot Tables
* Pivot Charts
* Slicers
* Conditional Formatting

Key Metrics:

* Total Products
* Total Brands
* Average Price
* Average Rating

### 7. Power BI Dashboard

Created interactive visualizations:

* Total Products KPI
* Total Brands KPI
* Average Price KPI
* Average Rating KPI
* Brand Analysis
* Price Segment Analysis
* Skin Type Analysis
* Top Rated Products
* Interactive Filters

---

## Key Insights

* Most products fall within the mid-price range.
* Several brands dominate the cosmetics market.
* Higher-priced products do not always have higher ratings.
* Certain products are suitable for multiple skin types.
* Rating trends vary significantly across brands.


## Dashboard Features

### Power BI

* Interactive slicers
* Dynamic KPIs
* Brand performance analysis
* Skin type insights

### Excel

* Pivot dashboards
* KPI cards
* Trend analysis
* Conditional formatting
