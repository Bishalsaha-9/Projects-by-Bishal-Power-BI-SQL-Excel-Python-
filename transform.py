import pandas as pd

# Load datasets
internal = pd.read_excel("internal_cost.xlsx")
benchmark = pd.read_csv("benchmark_prices.csv")
currency = pd.read_csv("currency_rates.csv")


# Fill missing values using benchmark
internal = internal.merge(benchmark[["Vendor", "Avg_Unit_Cost"]], on="Vendor", how="left")
internal["Unit_Cost"] = internal["Unit_Cost"].fillna(internal["Avg_Unit_Cost"])
# print(internal)

# Convert to INR
usd_to_inr = currency.loc[currency["Currency"]=="USD", "To_INR"].values[0]
internal["Unit_Cost_INR"] = internal["Unit_Cost"] * usd_to_inr
internal["Total_Cost_INR"] = internal["Unit_Cost_INR"] * internal["Quantity"]

print(internal["Unit_Cost"])

# Save clean dataset for Power BI
# internal.to_csv("solution_cost_final.csv", index=False)

