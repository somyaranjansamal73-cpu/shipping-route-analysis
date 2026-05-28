# ============================================
# FACTORY-TO-CUSTOMER SHIPPING ROUTE
# EFFICIENCY ANALYSIS
# ============================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ============================================
# STEP 1 - CREATE SAMPLE DATASET
# ============================================

data = {
    "Factory": [
        "Factory A", "Factory A", "Factory B",
        "Factory B", "Factory C", "Factory C",
        "Factory A", "Factory B", "Factory C",
        "Factory A"
    ],

    "Customer": [
        "Customer 1", "Customer 2", "Customer 3",
        "Customer 4", "Customer 5", "Customer 6",
        "Customer 7", "Customer 8", "Customer 9",
        "Customer 10"
    ],

    "Distance": [
        120, 340, 210, 560, 150,
        430, 280, 390, 180, 220
    ],

    "Shipping_Cost": [
        2000, 4500, 3000, 7000, 2500,
        5000, 3500, 4800, 2700, 3200
    ],

    "Delivery_Time": [
        2, 5, 3, 7, 2,
        6, 4, 5, 3, 4
    ]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Save dataset
df.to_csv("shipping_data.csv", index=False)

print("Dataset Created Successfully!")
print(df)

# ============================================
# STEP 2 - LOAD DATASET
# ============================================

print("\nLoading Dataset...\n")

data = pd.read_csv("shipping_data.csv")

print(data.head())

# ============================================
# STEP 3 - CHECK DATA INFORMATION
# ============================================

print("\nDataset Information:\n")
print(data.info())

print("\nMissing Values:\n")
print(data.isnull().sum())

# ============================================
# STEP 4 - BASIC DATA ANALYSIS
# ============================================

# Average Shipping Cost
avg_cost = data["Shipping_Cost"].mean()

# Average Delivery Time
avg_time = data["Delivery_Time"].mean()

# Maximum Distance
max_distance = data["Distance"].max()

# Minimum Distance
min_distance = data["Distance"].min()

print("\n========== ANALYSIS ==========")

print(f"Average Shipping Cost: {avg_cost}")

print(f"Average Delivery Time: {avg_time}")

print(f"Longest Distance: {max_distance}")

print(f"Shortest Distance: {min_distance}")

# ============================================
# STEP 5 - FIND MOST EFFICIENT ROUTES
# ============================================

efficient_routes = data.sort_values(
    by=["Shipping_Cost", "Delivery_Time"]
)

print("\nTop Efficient Routes:\n")

print(efficient_routes.head())

# ============================================
# STEP 6 - SHIPPING COST GRAPH
# ============================================

plt.figure(figsize=(8,5))

plt.bar(
    data["Customer"],
    data["Shipping_Cost"]
)

plt.title("Shipping Cost for Customers")

plt.xlabel("Customers")

plt.ylabel("Shipping Cost")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ============================================
# STEP 7 - DELIVERY TIME GRAPH
# ============================================

plt.figure(figsize=(8,5))

plt.plot(
    data["Customer"],
    data["Delivery_Time"],
    marker='o'
)

plt.title("Delivery Time Analysis")

plt.xlabel("Customers")

plt.ylabel("Delivery Time (Days)")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.show()

# ============================================
# STEP 8 - DISTANCE VS COST GRAPH
# ============================================

plt.figure(figsize=(8,5))

plt.scatter(
    data["Distance"],
    data["Shipping_Cost"]
)

plt.title("Distance vs Shipping Cost")

plt.xlabel("Distance")

plt.ylabel("Shipping Cost")

plt.grid(True)

plt.show()

# ============================================
# STEP 9 - FINAL INSIGHTS
# ============================================

print("\n========== FINAL INSIGHTS ==========")

lowest_cost = data.loc[
    data["Shipping_Cost"].idxmin()
]

fastest_delivery = data.loc[
    data["Delivery_Time"].idxmin()
]

print("\nLowest Cost Route:")
print(lowest_cost)

print("\nFastest Delivery Route:")
print(fastest_delivery)

print("\nProject Completed Successfully!")

# ============================================
# END OF PROJECT
# ============================================