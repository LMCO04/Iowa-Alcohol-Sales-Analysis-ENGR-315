import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy import stats

# ====================================
# Loading Data and Setup
# ====================================

# Load Data
data = pd.read_csv("../Data/Processed Data/daily_totals_2021.csv")

# Get day of year from "ordered on" data
data["ordered_on"] = pd.to_datetime(data["ordered_on"])

# Identify Holidays
holidays = [
    '2021-01-01', # New Years
    '2021-02-16', # Mardi Gras
    '2021-02-07', # Superbowl
    '2021-03-17', # St. Patricks
    '2021-05-05', # Cinco De Mayo
    '2021-07-04', # Independence Day 
    '2021-10-31', # Halloween
    '2021-11-25', # Thanksgiving
    '2021-12-25', # Christmas
]

print("Holidays: New Years, Mardi Gras, Superbowl, St. Patricks, Cinco De Mayo, Independence Day, Halloween, Thanksgiving, Christmas")

# ====================================
# Plotting
# ====================================

# First Figure
fig1, ax1 = plt.subplots(figsize=(8, 5))
ax1.scatter(data["ordered_on"], data["sales_liters"], label="Daily Sales")
ax1.xaxis.set_major_locator(mdates.MonthLocator())
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax1.set_xlabel('Month')
ax1.set_ylabel('Sales Volume (Liters)')
ax1.set_title('Daily Iowa Alcohol Sales by Volume 2021')
ax1.legend()

# Second Figure
# Start with First Figure
fig2, ax2 = plt.subplots(figsize=(8, 5))
ax2.scatter(data["ordered_on"], data["sales_liters"], color = 'gray', label="Daily Sales")

# Getting Holiday Weeks
for i, holiday_str in enumerate(holidays):

    holiday_date = pd.to_datetime(holiday_str)
    start_date = holiday_date - pd.Timedelta(days=7)
    end_date = holiday_date

    week = data[(data["ordered_on"]>= start_date) & (data["ordered_on"] < end_date)]
    
    # For the Legend
    label_text = "Holiday Week" if i == 0 else ""

    ax2.scatter(week["ordered_on"], week["sales_liters"], color='orange', label=label_text)

# From Holiday List Find Dates
holiday_dates = pd.to_datetime(holidays)
# Convert from Strings to Dates
holiday_data = data[data["ordered_on"].isin(holiday_dates)]

# Finish Plotting
ax2.scatter(holiday_data["ordered_on"], holiday_data["sales_liters"], color = 'blue', s = 120, label="Holidays")
average_daily_sales = data["sales_liters"].mean()
ax2.xaxis.set_major_locator(mdates.MonthLocator())
ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax2.set_xlabel('Month')
ax2.set_ylabel('Sales Volume (Liters)')
ax2.set_title('Daily Iowa Alcohol Sales by Volume 2021 on Holiday Weeks')
ax2.legend()

print()

# ====================================
# Calculations
# ====================================

print("Calculations:")
print()

# Percent Lift: Average of Averages

print("From percent lift:")

base_avg = data["sales_liters"].mean()

# Create Empty List
holiday_week_list = []

# Add Weeks to List by Selecting a Week for Each Holiday
for i, holiday_str in enumerate(holidays):

    holiday_date = pd.to_datetime(holiday_str)
    start_date = holiday_date - pd.Timedelta(days=7)

    week = data[(data["ordered_on"]>= start_date) & (data["ordered_on"] < holiday_date)]

    if not week.empty:
        week_avg = week["sales_liters"].mean()
        holiday_week_list.append(week_avg)

# Average of the Week Averages
average_of_averages = np.mean(holiday_week_list)

# Percent Lift
percent = ((average_of_averages - base_avg) / base_avg * 100)

print(f"The average purchases on a holiday week are {percent:.1f}% higher than normal weeks")

print()

# T-Test

print("From T-test:")

# List of Dates
all_holiday_week_dates = []

# Cycles Through Holiday Dates and the 7 days before them
for holiday_str in holidays:
    h_date = pd.to_datetime(holiday_str)
    for d in range(8):
        all_holiday_week_dates.append(h_date - pd.Timedelta(days=d))



holiday_week_sales = data[data["ordered_on"].isin(all_holiday_week_dates)]["sales_liters"]

# Flip Data and Throw Out Holidays
normal_sales = data[~data["ordered_on"].isin(all_holiday_week_dates)]["sales_liters"]

# T-Test
t_stat, p_value = stats.ttest_ind(holiday_week_sales, normal_sales, equal_var=False)


print(f"T-statistic: {t_stat:.2f}")
print(f"P-value: {p_value:.4f}")
if p_value < 0.05:
    print("Conclusion: The difference is statistically significant.")
else:
    print("Conclusion: The difference is NOT statistically significant.")

print()

# Peak Day Analysis

print("From peak day analysis:")

for holiday_str in holidays:
    h_date = pd.to_datetime(holiday_str)
    start_date = h_date - pd.Timedelta(days=7)

    week_data = data[(data["ordered_on"] >= start_date) & (data["ordered_on"] <= h_date)]

    if not week_data.empty:
        peak_row = week_data.loc[week_data["sales_liters"].idxmax()]
        
        peak_date = peak_row["ordered_on"].date()
        
        peak_sales = peak_row["sales_liters"]

        print(f"Holiday: {h_date.date()}, Peak Day: {peak_date}, Sales: {peak_sales:,.0f} Liters")
    else: print(f"Holiday: {h_date.date()}, No data")

# Plot Peak Days

fig3, ax3 = plt.subplots(figsize=(8, 5))

ax3.scatter(data["ordered_on"], data["sales_liters"], color = 'gray', label="Daily Sales")

ax3.scatter(holiday_data["ordered_on"], holiday_data["sales_liters"], color = 'blue', s = 120, label="Holidays")

for holiday_str in holidays:
    h_date = pd.to_datetime(holiday_str)
    start_date = h_date - pd.Timedelta(days=7)

    week_data = data[(data["ordered_on"] >= start_date) & (data["ordered_on"] <= h_date)]

    if not week_data.empty:

        peak_row = week_data.loc[week_data["sales_liters"].idxmax()]

        label_text = "Peak Sales Day" if holiday_str == holidays[0] else ""

        ax3.scatter(peak_row["ordered_on"], peak_row["sales_liters"], color = 'red', marker = '*', label = label_text, zorder = 5)

average_daily_sales = data["sales_liters"].mean()
ax3.xaxis.set_major_locator(mdates.MonthLocator())
ax3.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax3.set_xlabel('Month')
ax3.set_ylabel('Sales Volume (Liters)')
ax3.set_title('Daily Iowa Alcohol Sales by Volume 2021 on Holiday Weeks')
ax3.legend()

plt.show()

print("fin")
