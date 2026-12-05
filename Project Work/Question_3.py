import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Load csv

data = pd.read_csv("Data/Processed Data/daily_totals_2021.csv")

# Get day of year from "ordered on" data

data["ordered_on"] = pd.to_datetime(data["ordered_on"])

# Converts date to the number for the day of the year (0-365)

data["day_of_the_year"] = data["ordered_on"].dt.dayofyear

# Making lists for the day of year and the amount of alcohol ordered (liters)

list_day = data["day_of_the_year"].tolist()

list_liters = data["sales_liters"].tolist()

fig, ax = plt.subplots(figsize=(8, 5))

ax.scatter(data["ordered_on"], data["sales_liters"], label="Daily Sales")

ax.xaxis.set_major_locator(mdates.MonthLocator())

ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))

ax.set_xlabel('Month')

ax.set_ylabel('Sales Volume (Liters)')

ax.set_title('Daily Iowa Alcohol Sales by Volume 2021')

ax.legend()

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

fig2, ax2 = plt.subplots(figsize=(8, 5))

ax2.scatter(data["ordered_on"], data["sales_liters"], color = 'gray', label="Daily Sales")

for i, holiday_01 in enumerate(holidays):

    holiday_date = pd.to_datetime(holiday_01)

    start_date = holiday_date - pd.Timedelta(days=7)
    end_date = holiday_date

    week = data[(data["ordered_on"]>= start_date) & (data["ordered_on"] < end_date)]

    label_text = "Holiday Week" if i == 0 else ""

    ax2.scatter(week["ordered_on"], week["sales_liters"], color='orange', label=label_text)

holiday_dates = pd.to_datetime(holidays)

holiday_data = data[data["ordered_on"].isin(holiday_dates)]

ax2.scatter(holiday_data["ordered_on"], holiday_data["sales_liters"], color = 'blue', s = 120, label="Holidays")

average_daily_sales = data["sales_liters"].mean()

ax2.xaxis.set_major_locator(mdates.MonthLocator())

ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b'))

ax2.set_xlabel('Month')

ax2.set_ylabel('Sales Volume (Liters)')

ax2.set_title('Daily Iowa Alcohol Sales by Volume 2021 on Holiday Weeks')

ax2.legend()

plt.show()
