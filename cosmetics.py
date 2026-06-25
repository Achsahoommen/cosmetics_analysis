import pandas as pd
import matplotlib.pyplot as plt

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet

# ====================================
# LOAD DATA
# ====================================

df = pd.read_excel(
    r"C:\Users\achsa\OneDrive\Desktop\project\2026\project\datasets\cosmetics_cleaned.xlsx"
)

# Remove unnamed columns
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

print(df.shape)

# ====================================
# KPI ANALYSIS
# ====================================

total_products = len(df)
total_brands = df["Brand"].nunique()
avg_price = round(df["Price"].mean(), 2)
avg_rating = round(df["Rank"].mean(), 2)

print("Total Products:", total_products)
print("Total Brands:", total_brands)
print("Average Price:", avg_price)
print("Average Rating:", avg_rating)

# ====================================
# CATEGORY ANALYSIS
# ====================================

category_analysis = (
    df.groupby("Label")
      .size()
      .reset_index(name="ProductCount")
      .sort_values("ProductCount", ascending=False)
)

# ====================================
# TOP BRANDS
# ====================================

top_brands = (
    df.groupby("Brand")
      .size()
      .reset_index(name="ProductCount")
      .sort_values("ProductCount", ascending=False)
      .head(10)
)

# ====================================
# MOST EXPENSIVE PRODUCTS
# ====================================

expensive_products = (
    df.sort_values("Price", ascending=False)
      [["Name", "Brand", "Price"]]
      .head(10)
)

# ====================================
# TOP RATED PRODUCTS
# ====================================

top_rated = (
    df.sort_values("Rank", ascending=False)
      [["Name", "Brand", "Rank"]]
      .head(10)
)

# ====================================
# SKIN TYPE ANALYSIS
# ====================================

skin_analysis = pd.DataFrame({
    "SkinType": [
        "Combination",
        "Dry",
        "Normal",
        "Oily",
        "Sensitive"
    ],
    "Products": [
        df["Combination"].sum(),
        df["Dry"].sum(),
        df["Normal"].sum(),
        df["Oily"].sum(),
        df["Sensitive"].sum()
    ]
})

# ====================================
# PRICE SEGMENT
# ====================================

df["PriceSegment"] = pd.cut(
    df["Price"],
    bins=[0, 25, 75, float("inf")],
    labels=["Budget", "Mid-Range", "Premium"]
)

price_segment = (
    df["PriceSegment"]
      .value_counts()
      .reset_index()
)

# ====================================
# KPI TABLE
# ====================================

kpi = pd.DataFrame({
    "KPI": [
        "Total Products",
        "Total Brands",
        "Average Price",
        "Average Rating"
    ],
    "Value": [
        total_products,
        total_brands,
        avg_price,
        avg_rating
    ]
})

# ====================================
# EXPORT ANALYSIS TO EXCEL
# ====================================

excel_file = r"C:\Users\achsa\OneDrive\Desktop\project\2026\project\cosmetics_analysis.xlsx"

with pd.ExcelWriter(excel_file) as writer:

    kpi.to_excel(writer,
                 sheet_name="KPI",
                 index=False)

    category_analysis.to_excel(writer,
                               sheet_name="Categories",
                               index=False)

    top_brands.to_excel(writer,
                        sheet_name="Brands",
                        index=False)

    top_rated.to_excel(writer,
                       sheet_name="TopRated",
                       index=False)

    expensive_products.to_excel(writer,
                                sheet_name="Expensive",
                                index=False)

    skin_analysis.to_excel(writer,
                           sheet_name="SkinType",
                           index=False)

    price_segment.to_excel(writer,
                           sheet_name="PriceSegment",
                           index=False)

print("Excel Exported Successfully!")

# ====================================
# CHART 1 - TOP BRANDS
# ====================================

plt.figure(figsize=(10, 5))
plt.bar(top_brands["Brand"], top_brands["ProductCount"])
plt.title("Top 10 Brands by Product Count")
plt.xlabel("Brand")
plt.ylabel("Products")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_brands.png")
plt.close()

# ====================================
# CHART 2 - PRODUCT CATEGORIES
# ====================================

plt.figure(figsize=(10, 5))
plt.bar(category_analysis["Label"],
        category_analysis["ProductCount"])
plt.title("Products by Category")
plt.xlabel("Category")
plt.ylabel("Products")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("product_categories.png")
plt.close()

# ====================================
# CHART 3 - PRICE DISTRIBUTION
# ====================================

plt.figure(figsize=(8, 5))
df["Price"].hist(bins=20)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("price_distribution.png")
plt.close()

# ====================================
# CHART 4 - SKIN TYPE PRODUCTS
# ====================================

plt.figure(figsize=(8, 5))
plt.bar(
    skin_analysis["SkinType"],
    skin_analysis["Products"]
)
plt.title("Products by Skin Type")
plt.xlabel("Skin Type")
plt.ylabel("Products")
plt.tight_layout()
plt.savefig("skin_type_products.png")
plt.close()

print("Charts Exported Successfully!")

# ====================================
# PDF REPORT
# ====================================

pdf_file = r"C:\Users\achsa\OneDrive\Desktop\project\2026\project\Cosmetics.pdf"

doc = SimpleDocTemplate(pdf_file)

styles = getSampleStyleSheet()

elements = []

# Title
elements.append(
    Paragraph("Cosmetics Analysis Report",
              styles["Title"])
)

elements.append(Spacer(1, 12))

# KPI Section
elements.append(
    Paragraph("KPI Summary",
              styles["Heading1"])
)

elements.append(
    Paragraph(f"Total Products: {total_products}",
              styles["Normal"])
)

elements.append(
    Paragraph(f"Total Brands: {total_brands}",
              styles["Normal"])
)

elements.append(
    Paragraph(f"Average Price: ${avg_price}",
              styles["Normal"])
)

elements.append(
    Paragraph(f"Average Rating: {avg_rating}",
              styles["Normal"])
)

elements.append(PageBreak())

# Chart 1
elements.append(
    Paragraph("Top Brands",
              styles["Heading1"])
)
elements.append(
    Image("top_brands.png",
          width=450,
          height=250)
)

elements.append(Spacer(1, 20))

# Chart 2
elements.append(
    Paragraph("Product Categories",
              styles["Heading1"])
)
elements.append(
    Image("product_categories.png",
          width=450,
          height=250)
)

elements.append(PageBreak())

# Chart 3
elements.append(
    Paragraph("Price Distribution",
              styles["Heading1"])
)
elements.append(
    Image("price_distribution.png",
          width=450,
          height=250)
)

elements.append(Spacer(1, 20))

# Chart 4
elements.append(
    Paragraph("Products by Skin Type",
              styles["Heading1"])
)
elements.append(
    Image("skin_type_products.png",
          width=450,
          height=250)
)

# Create PDF
doc.build(elements)

print("PDF Report Created Successfully!")
print(pdf_file)
