"""Fit the depreciation models and export both figures as PDF and PNG."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save the figures without needing to open a window.
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, StrMethodFormatter
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

root = Path(__file__).resolve().parent
figures = root / "docs" / "figures"
figures.mkdir(parents=True, exist_ok=True)

cars = pd.read_csv(root / "data" / "ToyotaCorolla.csv")
source_rows = len(cars)

# Treat blank, non-numeric and infinite entries as unusable.
cars = cars.apply(pd.to_numeric, errors="coerce").replace([np.inf, -np.inf], np.nan)
missing = cars.isna().any(axis=1)
cars = cars.loc[~missing].copy()

# A price must be positive. Age and odometer readings cannot be negative.
invalid = (cars["Price"] <= 0) | (cars["Age_08_04"] < 0) | (cars["KM"] < 0)
cars = cars.loc[~invalid].copy()
cars["Age_years"] = cars["Age_08_04"] / 12
zero_age = cars["Age_years"] == 0

print(f"Source rows: {source_rows:,}")
print(f"Rows with missing or non-numeric/non-finite values: {missing.sum()}")
print(f"Invalid rows among the remaining records: {invalid.sum()}")
print(f"Zero-age rows among valid records: {zero_age.sum()}")
print(f"Price range: €{cars['Price'].min():,.0f}–€{cars['Price'].max():,.0f}")
print(f"Age range: {cars['Age_08_04'].min()}–{cars['Age_08_04'].max()} months")
print(f"Odometer range: {cars['KM'].min():,}–{cars['KM'].max():,} km")


def exponential(age, initial_value, rate):
    return initial_value * np.exp(-rate * age)


def fit_exponential(age, price):
    # These starting guesses give curve_fit values on a reasonable scale.
    # It adjusts both parameters to minimise squared price errors in euros.
    parameters, _ = curve_fit(
        exponential, age, price, p0=(price.max(), 0.15), bounds=(0, np.inf)
    )
    return parameters


def rmse(observed, fitted):
    return np.sqrt(np.mean((observed - fitted) ** 2))


def save_figure(figure, name):
    figure.savefig(figures / f"{name}.pdf")
    figure.savefig(figures / f"{name}.png", dpi=180)
    plt.close(figure)


# Analysis 1. Fit and score both models on the same valid records.
age = cars["Age_years"]
price = cars["Price"]
slope, linear_v0 = np.polyfit(age, price, 1)
linear_k = -slope
exp_v0, exp_k = fit_exponential(age, price)
linear_rmse = rmse(price, linear_v0 - linear_k * age)
exp_rmse = rmse(price, exponential(age, exp_v0, exp_k))

print(f"\nAnalysis 1 ({len(cars):,} cars)")
print(f"Linear: V0 = €{linear_v0:,.2f}, k = €{linear_k:,.2f}/year, "
      f"RMSE = €{linear_rmse:,.2f}")
print(f"Exponential: V0 = €{exp_v0:,.2f}, k = {exp_k:.6f}/year, "
      f"RMSE = €{exp_rmse:,.2f}")
print(f"Exponential annual decline: {100 * (1 - np.exp(-exp_k)):.2f}%")

plt.rcParams.update({
    "font.size": 11, "text.color": "#17283c", "axes.labelcolor": "#17283c",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#abb8c6", "xtick.color": "#364c62",
    "ytick.color": "#364c62", "grid.color": "#dfe7ed", "pdf.fonttype": 42,
})

age_grid = np.linspace(age.min(), age.max(), 250)
fig, ax = plt.subplots(figsize=(8, 4.65), layout="constrained")
ax.set_axisbelow(True)
ax.grid(axis="y")
ax.scatter(age, price, s=12, color="#678399", alpha=0.33, linewidths=0,
           label="Observed asking prices")
ax.plot(age_grid, linear_v0 - linear_k * age_grid, color="#9b431e",
        linestyle="--", linewidth=2.3, label="Linear fit")
ax.plot(age_grid, exponential(age_grid, exp_v0, exp_k), color="#086a6c",
        linewidth=2.6, label="Exponential fit")
ax.set(xlabel="Vehicle age (years)", ylabel="Asking price (€)")
ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
ax.legend(loc="upper right", frameon=False)
save_figure(fig, "price-by-age")

# Analysis 2. Annualise each car's mileage and put it in one usage group.
usage = cars.loc[~zero_age].copy()
usage["KM_per_year"] = usage["KM"] / usage["Age_years"]
annual_km = usage["KM_per_year"]
groups = {
    "Low": usage.loc[annual_km < 10_000],
    "Medium": usage.loc[annual_km.between(10_000, 20_000, inclusive="both")],
    "High": usage.loc[annual_km > 20_000],
}
styles = {"Low": ("#086a6c", "-"), "Medium": ("#3c529b", "--"),
          "High": ("#9b431e", "-.")}

# Plot only the age range shared by all three groups. Set fitted value
# at the youngest shared age to 100% in each group to compare rates.
shared_start = max(group["Age_years"].min() for group in groups.values())
shared_end = min(group["Age_years"].max() for group in groups.values())
shared_ages = np.linspace(shared_start, shared_end, 250)

print(f"\nAnalysis 2 ({len(usage):,} cars)")
print(f"Common age range: {shared_start * 12:.0f}–{shared_end * 12:.0f} months")
fig, ax = plt.subplots(figsize=(8, 4.65), layout="constrained")
ax.set_axisbelow(True)
ax.grid(axis="y")

for name, group in groups.items():
    group_age = group["Age_years"]
    group_v0, group_k = fit_exponential(group_age, group["Price"])
    annual_decline = 100 * (1 - np.exp(-group_k))
    relative_value = np.exp(-group_k * (shared_ages - shared_start))
    age_six_value = 100 * np.exp(-group_k * (6 - shared_start))
    print(f"{name}: n = {len(group)}, ages = {group['Age_08_04'].min()}–"
          f"{group['Age_08_04'].max()} months, V0 = €{group_v0:,.2f}, "
          f"k = {group_k:.6f}/year, annual decline = {annual_decline:.2f}%, "
          f"remaining at six years = {age_six_value:.1f}%")
    color, line_style = styles[name]
    ax.plot(shared_ages, relative_value, color=color, linestyle=line_style,
            linewidth=2.6, label=f"{name} usage (n = {len(group)})")

ax.set(xlabel="Vehicle age (years)", ylabel=f"Fitted value relative to {shared_start * 12:.0f} months")
ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))
ax.legend(loc="upper right", frameon=False)
save_figure(fig, "value-by-usage")
