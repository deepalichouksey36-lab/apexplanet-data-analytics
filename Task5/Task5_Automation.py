
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

df = pd.read_csv("Task5_input_data.csv")

os.makedirs("Task5_Automation_Output", exist_ok=True)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

kpis = pd.DataFrame({
    "Metric": ["Total Sales", "Total Profit", "Total Orders", "Total Quantity"],
    "Value": [total_sales, total_profit, total_orders, total_quantity]
})

kpis.to_csv("Task5_Automation_Output/KPI_Report.csv", index=False)

for column, filename, title in [
    ("Category", "Category_Sales.png", "Category-wise Sales"),
    ("Region", "Region_Sales.png", "Region-wise Sales")
]:
    chart_data = df.groupby(column)["Sales"].sum()
    plt.figure(figsize=(8, 5))
    chart_data.plot(kind="bar")
    plt.title(title)
    plt.xlabel(column)
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("Task5_Automation_Output/" + filename)
    plt.close()

with open("Task5_Automation_Output/Business_Summary.txt", "w") as f:
    f.write("SUPERSTORE BUSINESS SUMMARY\\n")
    f.write(f"Total Sales: {total_sales:.2f}\\n")
    f.write(f"Total Profit: {total_profit:.2f}\\n")
    f.write(f"Total Orders: {total_orders}\\n")
    f.write(f"Total Quantity: {total_quantity}\\n")

print("Automation Pipeline Completed Successfully!")
