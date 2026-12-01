# ISM2411 Lab 15 - Aggregate & Chart - Capstone Warm-up
# Krish Patel

# Self-Assessment

# 1. The four charts use clear titles, axis labels, and appropriate
# chart types to help viewers quickly understand the findings.
# The histogram may require more attention because of extreme order values.

# 2. South generated $603,707.36 in revenue, which was 28.71%
# above the average regional revenue.
# December generated $203,267.75 in revenue, which was 27.38%
# above the average monthly revenue.
# The mean order size was $409.70 compared to a median of $144.99,
# showing that large orders increased the average.

# 3. The most challenging part was selecting appropriate charts
# and interpreting the results. This lab helped me understand how
# to turn aggregated data into meaningful business findings.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import calendar

# Load the cleaned sales dataset
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

Path("charts").mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


# Exercise 1: Revenue by Region
# Business question: Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

# Seaborn version for Exercise 5
plt.figure(figsize=(9, 6))
sns.barplot(data=region_revenue, x="region", y="revenue",
            order=region_revenue["region"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

# The South region generated the most revenue at $603,707.36.


# Exercise 2: Monthly Revenue Trend
# Business question: Which month generates the highest revenue?

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue.index, monthly_revenue.values,
         marker="o", color="darkgreen", linewidth=2)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13), list(calendar.month_abbr)[1:])
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

# December had the highest revenue at $203,267.75,
# which was 27.38% above the monthly average.


# Exercise 3: Order Size Distribution
# Business question: How are individual order revenues distributed?

plt.figure(figsize=(9, 6))
plt.hist(df["revenue"], bins=20, color="mediumpurple",
         edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

# The distribution is right-skewed, so the median is a better
# representation of a typical order because large orders inflate the mean.


# Exercise 4: Custom Business Question
# Which product category has the highest average order revenue?

category_revenue = df.groupby("product_category")["revenue"].mean()
category_revenue = category_revenue.sort_values()

plt.figure(figsize=(10, 6))
plt.barh(category_revenue.index, category_revenue.values,
         color="teal")
plt.title("Average Order Revenue by Product Category")
plt.xlabel("Average Order Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

# A horizontal bar chart makes it easy to compare average order
# revenue across categories and keeps category labels readable.


# Exercise 5: Seaborn Version
# The Exercise 1 chart uses Seaborn instead of Matplotlib's bar function.
# Seaborn accepts DataFrame column names directly, making it easier
# to create charts without separately passing x and y values.


# Exercise 6: Multiple Aggregations

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nRegional Summary:")
print(region_summary.round(2))

# South has the most orders with 1,457.
# North has the highest average order value at $453.63.


# Exercise 7: Script Tidy-Up
# Section comments and business questions are included before each chart.
