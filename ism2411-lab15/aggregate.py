#Reflection

#1) Q1, Q2, and Q4 are clear. Q3 is hard to read
# because one $59,994 order squishes the bars so I would limit the x-axis.

#2) Q1: South drove $655,449.95 in revenue 
# Q2: November drove $241,037.55 in revenue which is 41.5% above the average month.
# Q3: The mean order ($440.97) 


#3) The hardest parts were the matplotlib crash and the Q3 outlier.




import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

# ==========================================
# Q1: Revenue by region
# Question: Which region brings in the most revenue?
# ==========================================

totals = df.groupby("region")["revenue"].sum().reset_index()
totals = totals.sort_values("revenue", ascending=False)

plt.bar(totals["region"], totals["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top = totals.iloc[0]
print("Top region:", top["region"], "with $", round(top["revenue"], 2))

#The top region is south with $655449.95 in revenue




# ==========================================
# Q2: Monthly revenue trend
# Question: In which month is revenue highest and how does it compare to average?
# ==========================================

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum()

plt.plot(monthly.index, monthly.values, marker="o", color="green")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak = monthly.idxmax()
percent_above = (monthly.max() / monthly.mean() - 1) * 100
print("Peak month:", peak)
print("Percent above average:", round(percent_above, 1))

# Peak month is november which is the 11th month and its 41.5% above the average.


# ==========================================
# Q3: Order size distribution
# Question: What does a typical order look like 
# ==========================================


plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of orders")
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median:", round(df["revenue"].median(), 2))
print("Mean:", round(df["revenue"].mean(), 2))

# The distribution is all to the left which means analyst should use the median and not the mean because a few oders can inflate the mean


# ==========================================
# Q4: Revenue by product category
# Question: Which product categories drive the most revenue?
# ==========================================


#Bar chart because im comparing totals across categories

categories = df.groupby("product_category")["revenue"].sum().reset_index()
categories = categories.sort_values("revenue", ascending=True)

plt.barh(categories["product_category"], categories["revenue"], color="purple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()




# ==========================================
# Q5: Seaborn version of Q1
# Question: Does Seaborn change how the region revenue chart looks?
# ==========================================
import seaborn as sns

plt.figure()
sns.barplot(data=totals, x="region", y="revenue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q5_seaborn.png")
plt.close()

#Difference: Seaborns bars are a slightly darker blue, and I didn't have to set a color.


#Exercise 6: Multiple aggregations

summary = df.groupby("region")["revenue"].agg(["sum", "count"]).reset_index()
summary.columns = ["region", "total_revenue", "order_count"]
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)

# South has the most orders and West has the highest average order value


#Exercise 7: Notebook tidy up

