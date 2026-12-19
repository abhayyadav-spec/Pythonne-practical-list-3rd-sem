# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 5 | Question: 5.3
# Executive Business Analytics Dashboard

import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([120, 135, 128, 150, 165, 172, 180, 176, 195, 210, 225, 240])
expenses = np.array([80, 85, 82, 90, 98, 105, 108, 110, 115, 122, 130, 138])
profit = revenue - expenses
ad_spend = np.array([8, 9, 8, 11, 12, 13, 14, 13, 15, 17, 18, 20])
category_sales = {"Electronics": 420, "Clothing": 310, "Furniture": 250, "Stationery": 180}
order_values = np.array([250, 400, 550, 600, 750, 800, 900, 1100, 1250, 1400,
                         1600, 1800, 2100, 2400, 2800, 3200, 3700, 4200, 5000, 6500])

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Executive Business Analytics Dashboard", fontsize=16)

# 1. Monthly revenue vs expenses.
ax = axes[0, 0]
ax.plot(months, revenue, marker="o", label="Revenue")
ax.plot(months, expenses, marker="s", label="Expenses")
ax.set_title("Monthly Revenue vs Expenses")
ax.set_ylabel("Amount (units)")
ax.legend()
ax.grid(True, alpha=0.3)

# 2. Advertising spend vs profit.
ax = axes[0, 1]
ax.scatter(ad_spend, profit, label="Monthly performance")
ax.set_title("Advertising Spend vs Profit")
ax.set_xlabel("Advertising spend")
ax.set_ylabel("Profit")
ax.legend()
ax.grid(True, alpha=0.3)

# 3. Category-wise sales.
ax = axes[1, 0]
ax.bar(list(category_sales.keys()), list(category_sales.values()), label="Sales")
ax.set_title("Category-wise Sales")
ax.set_ylabel("Sales (units)")
ax.tick_params(axis="x", rotation=15)
ax.legend()
ax.grid(axis="y", alpha=0.3)

# 4. Order value distribution.
ax = axes[1, 1]
ax.hist(order_values, bins=7, edgecolor="black", label="Orders")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order value")
ax.set_ylabel("Frequency")
ax.legend()
ax.grid(axis="y", alpha=0.3)

fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=300)
plt.show()
print("Dashboard saved as dashboard.png")
