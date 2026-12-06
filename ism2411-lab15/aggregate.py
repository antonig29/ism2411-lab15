import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

#Exercise 1:Q1 revenue by region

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


#Exercise 2:Q2 monthly revenue trend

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


#Exercise 3: Q3 order size distribution


plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of orders")
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median:", round(df["revenue"].median(), 2))
print("Mean:", round(df["revenue"].mean(), 2))

# The distribution is all to the left which means analyst should use the median and not the mean because a few oders can inflate the mean


#Exercise 4: Q4 your own business question

#Which product categories bring in the most revenue?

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




#Exercise 5: Seaborn version
import seaborn as sns

plt.figure()
sns.barplot(data=totals, x="region", y="revenue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q5_seaborn.png")
plt.close()

#Difference: Seaborns bars are a slightly darker blue, and I didn't have to set a color.
