# ==========================================================
# APEXPLANET TASK 5
# Executive Summary Report Generator
# ==========================================================

import os
import pandas as pd
import matplotlib.pyplot as plt

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

# ==========================================================
# CREATE CHART FOLDER
# ==========================================================

chart_folder = "reports/charts"
os.makedirs(chart_folder, exist_ok=True)

# ==========================================================
# LOAD CLEANED DATASET
# ==========================================================

dataset_path = "data/cleaned/ecommerce_dataset_cleaned.csv"

df = pd.read_csv(dataset_path)

# ==========================================================
# VERIFY REQUIRED COLUMNS
# ==========================================================

required_columns = [
    "product_id",
    "product_name",
    "category",
    "price",
    "units_sold",
    "rating",
    "in_stock"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing Columns : {missing_columns}")

# ==========================================================
# CREATE TOTAL SALES COLUMN
# ==========================================================

df["total_sales"] = df["price"] * df["units_sold"]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing Columns : {missing_columns}"
    )

# ==========================================================
# KPI CALCULATION
# ==========================================================

total_sales = df["total_sales"].sum()

total_products = len(df)

average_price = df["price"].mean()

average_rating = df["rating"].mean()

total_units_sold = df["units_sold"].sum()

products_in_stock = df["in_stock"].sum()

# ==========================================================
# PDF SETUP
# ==========================================================

pdf_path = "reports/Executive_Summary_Report.pdf"

doc = SimpleDocTemplate(pdf_path)

styles = getSampleStyleSheet()

title_style = styles["Title"]
title_style.alignment = TA_CENTER

heading_style = styles["Heading2"]

body_style = styles["BodyText"]

story = []

# ==========================================================
# CREATE CHARTS
# ==========================================================

# ----------------------------
# Category Sales Bar Chart
# ----------------------------

category_sales = (
    df.groupby("category")["total_sales"]
      .sum()
      .sort_values(ascending=False)
)

plt.figure(figsize=(6,4))

plt.bar(
    category_sales.index,
    category_sales.values
)

plt.title("Category-wise Total Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")

category_chart = os.path.join(
    chart_folder,
    "category_sales.png"
)

plt.tight_layout()
plt.savefig(category_chart, dpi=300)
plt.close()


# ----------------------------
# Sales Share Pie Chart
# ----------------------------

plt.figure(figsize=(5,5))

plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Share by Category")

pie_chart = os.path.join(
    chart_folder,
    "sales_share.png"
)

plt.tight_layout()
plt.savefig(pie_chart, dpi=300)
plt.close()


# ----------------------------
# Average Rating Chart
# ----------------------------

rating_chart_data = (
    df.groupby("category")["rating"]
      .mean()
)

plt.figure(figsize=(6,4))

plt.bar(
    rating_chart_data.index,
    rating_chart_data.values
)

plt.title("Average Rating by Category")
plt.xlabel("Category")
plt.ylabel("Average Rating")

rating_chart = os.path.join(
    chart_folder,
    "rating_chart.png"
)

plt.tight_layout()
plt.savefig(rating_chart, dpi=300)
plt.close()

print("Charts Generated Successfully!")

# ==========================================================
# PAGE 1
# ==========================================================

# ----------------------------------------------------------
# COMPANY BRANDING
# ----------------------------------------------------------

story.append(
    Paragraph(
        "ApexPlanet Software Pvt. Ltd.",
        title_style
    )
)

story.append(
    Paragraph(
        "Task 5 - Executive Summary Report",
        heading_style
    )
)

story.append(Spacer(1,0.25*inch))

# ----------------------------------------------------------
# EXECUTIVE SUMMARY
# ----------------------------------------------------------

story.append(
    Paragraph(
        "Executive Summary",
        heading_style
    )
)

summary = """
This report presents an analysis of an e-commerce sales dataset
using Python, Pandas, Matplotlib and Power BI.

The objective of this project is to clean business data,
generate KPIs, create dashboards and automate report generation.

The generated insights help businesses improve inventory,
sales strategy and customer satisfaction through
data-driven decision making.
"""

story.append(
    Paragraph(summary, body_style)
)

story.append(Spacer(1,0.20*inch))

# ----------------------------------------------------------
# DASHBOARD SCREENSHOT
# ----------------------------------------------------------

story.append(
    Paragraph(
        "Power BI Dashboard",
        heading_style
    )
)

dashboard = Image(
    "reports/dashboard_screenshot.png",
    width=6.6*inch,
    height=3.6*inch
)

story.append(dashboard)

story.append(Spacer(1,0.20*inch))

# ----------------------------------------------------------
# KPI TABLE
# ----------------------------------------------------------

story.append(
    Paragraph(
        "Key Performance Indicators (KPIs)",
        heading_style
    )
)

kpi_table = [

["Metric","Value"],

["Total Sales",f"{total_sales:,.2f}"],

["Total Products",f"{total_products:,}"],

["Average Price",f"{average_price:.2f}"],

["Average Rating",f"{average_rating:.2f}/5"],

["Units Sold",f"{total_units_sold:,}"],

["Products In Stock",f"{products_in_stock:,}"]

]

table = Table(
    kpi_table,
    colWidths=[3.5*inch,2.2*inch]
)

table.setStyle(

TableStyle([

("BACKGROUND",(0,0),(-1,0),colors.darkblue),

("TEXTCOLOR",(0,0),(-1,0),colors.white),

("GRID",(0,0),(-1,-1),1,colors.black),

("BACKGROUND",(0,1),(-1,-1),colors.beige),

("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

("ALIGN",(0,0),(-1,-1),"CENTER"),

("BOTTOMPADDING",(0,0),(-1,0),10)

])

)

story.append(table)

# ----------------------------------------------------------
# PAGE BREAK
# ----------------------------------------------------------

story.append(PageBreak())

# ==========================================================
# PAGE 2 (OPTIMIZED)
# ==========================================================

story.append(Paragraph("Top 5 Business Insights", heading_style))

insights = """
1. Electronics category generated the highest sales revenue.<br/><br/>
2. High-selling products contributed significantly to overall business revenue.<br/><br/>
3. Average customer rating indicates opportunities to improve product quality.<br/><br/>
4. Most products are available in stock, indicating healthy inventory.<br/><br/>
5. Sales analysis helps identify profitable product categories for future growth.
"""

story.append(Paragraph(insights, body_style))
story.append(Spacer(1, 0.10 * inch))

# ==========================================================
# CHARTS
# ==========================================================

story.append(Paragraph("Visual Analysis", heading_style))
story.append(Spacer(1, 0.05 * inch))

chart1 = Image(category_chart, width=2.5*inch, height=1.8*inch)
chart2 = Image(pie_chart, width=2.5*inch, height=1.8*inch)

chart_table = Table([[chart1, chart2]])
chart_table.setStyle(TableStyle([
    ("ALIGN",(0,0),(-1,-1),"CENTER"),
    ("BOTTOMPADDING",(0,0),(-1,-1),4)
]))

story.append(chart_table)

story.append(Spacer(1,0.08*inch))

chart3 = Image(rating_chart, width=5.0*inch, height=1.9*inch)
story.append(chart3)

story.append(Spacer(1,0.08*inch))

# ==========================================================
# BUSINESS RECOMMENDATIONS
# ==========================================================

story.append(Paragraph("Business Recommendations", heading_style))

recommendation = """
• Increase inventory for high-selling products.<br/>
• Improve product quality to increase customer ratings.<br/>
• Invest more marketing budget in top-performing categories.
"""

story.append(Paragraph(recommendation, body_style))

story.append(Spacer(1,0.08*inch))

# ==========================================================
# CONCLUSION
# ==========================================================

conclusion_text = """
<b>Conclusion</b><br/><br/>

This automated report demonstrates how Python, Pandas,
Matplotlib and Power BI can be integrated to transform raw
data into meaningful business insights.

The generated dashboard, KPIs and charts help organizations
make better data-driven decisions.
"""

story.append(Paragraph(conclusion_text, body_style))

story.append(Spacer(1,0.10*inch))

# ==========================================================
# FOOTER
# ==========================================================

story.append(
    Paragraph("<b>Prepared By:</b> Ajay Kumar Giri", body_style)
)

story.append(
    Paragraph("<b>Internship:</b> ApexPlanet Software Pvt. Ltd.", body_style)
)

# ==========================================================
# BUILD PDF
# ==========================================================

doc.build(story)

print("=" * 60)
print("Executive Summary Report Generated Successfully!")
print(f"Saved To : {pdf_path}")
print("=" * 60)