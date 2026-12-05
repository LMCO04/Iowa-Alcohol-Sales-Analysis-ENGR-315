
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind
from pathlib import Path

# Question 2: Which Iowa county has the highest liquor sales,
# and how do liquor sales compare across different regions?

# Sort counties into regions
regions = {
    "Northwest": ["Lyon", "Osceola", "Dickinson", "Emmet", "Sioux", "O'Brien", "Clay",
                  "Palo Alto", "Plymouth", "Cherokee", "Buena Vista", "Pocahontas",
                  "Humboldt", "Woodbury", "Ida", "Sac", "Calhoun", "Webster",
                  "Monona", "Crawford", "Carroll"],

    "Northeast": ["Winnebago", "Worth", "Mitchell", "Howard", "Winneshiek", "Allamakee",
                  "Hancock", "Cerro Gordo", "Floyd", "Chickasaw", "Kossuth", "Wright",
                  "Franklin", "Butler", "Bremer", "Fayette", "Clayton", "Black Hawk",
                  "Buchanan", "Delaware", "Dubuque", "Grundy", "Benton", "Linn",
                  "Jones", "Jackson", "Clinton"],

    "Central":   ["Greene", "Boone", "Story", "Hamilton", "Hardin", "Marshall", "Tama",
                  "Poweshiek", "Dallas", "Polk", "Jasper", "Guthrie", "Madison",
                  "Warren", "Marion", "Mahaska"],

    "Southwest": ["Harrison", "Shelby", "Audubon", "Pottawattamie", "Cass", "Adair",
                  "Mills", "Montgomery", "Adams", "Fremont", "Page", "Taylor",
                  "Ringgold", "Union", "Clarke", "Decatur"],

    "Southeast": ["Lucas", "Wayne", "Appanoose", "Monroe", "Wapello", "Davis",
                  "Van Buren", "Jefferson", "Keokuk", "Washington", "Henry",
                  "Des Moines", "Lee", "Louisa", "Muscatine", "Scott", "Johnson",
                  "Iowa", "Cedar"],
}

# Load the processed county sales data
folder = Path(__file__).resolve().parent
data = pd.read_csv(folder.parent / "Data" / "Processed Data" / "county_totals_2021.csv")


# Find which region each county belongs to
def get_region(county):
    for region in regions:
        for name in regions[region]:
            if str(county).strip().upper() == name.upper():
                return region
    return "Unknown"


# Add the region to each county
data["region"] = data["county_name"].apply(get_region)

# Check for counties that could not be assigned to a region
unknown = data[data["region"] == "Unknown"]

print("Unassigned counties:")
print(unknown["county_name"].to_string(index=False))
print()

# Remove records without a known county region
data = data[data["region"] != "Unknown"]

# Sort counties by sales dollars
county_sales = data.sort_values("sales_dollars", ascending=False)

# Find the county with the highest sales
top_county = county_sales.iloc[0]

print("Question 2: Iowa Liquor Sales (2021)")
print("County with the highest sales:", top_county["county_name"])
print("Total sales: $", round(top_county["sales_dollars"], 2))
print()

# Calculate total sales for each region
region_totals = data.groupby("region")["sales_dollars"].sum()

print("Total sales by region ($):")
print(region_totals.round(2))
print()

# Calculate average sales per county in each region
region_average = data.groupby("region")["sales_dollars"].mean()

print("Average sales per county by region ($):")
print(region_average.round(2))
print()


# Statistical Test: Central Iowa vs. Other Regions

# Central Iowa had the highest average county sales in our initial
# analysis, so we are exploring whether its average differs from
# the other four regions combined.

# Separate the county sales into two groups
central = data[data["region"] == "Central"]["sales_dollars"]
other = data[data["region"] != "Central"]["sales_dollars"]

# H0: The two groups have the same mean county sales.
# H1: The two groups have different mean county sales.

# Welch's t-test allows the groups to have different variances
t_stat, p_value = ttest_ind(central, other, equal_var=False)

alpha = 0.05

print("Welch's T-Test: Central Iowa vs. Other Regions")
print("Central Iowa average: $", round(np.mean(central), 2))
print("Other regions average: $", round(np.mean(other), 2))
print("t-statistic:", round(t_stat, 4))
print("p-value:", round(p_value, 5))

# Compare the p-value to our significance level
if p_value < alpha:
    print("Reject H0: The mean county sales are significantly different.")
else:
    print("Fail to reject H0: There is not enough evidence of a difference.")

print()


# Polk County Comparison

# Polk County had much higher sales than most counties.
# Compare Central Iowa's average with and without Polk County
# to see how much it affects the regional average.

central_without_polk = data[
    (data["region"] == "Central") &
    (data["county_name"] != "POLK")
]["sales_dollars"]

print("Polk County Comparison")
print("Central average with Polk: $", round(central.mean(), 2))
print("Central average without Polk: $", round(central_without_polk.mean(), 2))
print("Other regions average: $", round(other.mean(), 2))
print()


# Graph average county liquor sales for each region
plt.figure(figsize=(9, 5))
plt.bar(region_average.index, region_average.values)

plt.title("Average County Liquor Sales by Region in Iowa (2021)")
plt.xlabel("Region")
plt.ylabel("Average Sales per County ($)")
plt.xticks(rotation=20)
plt.tight_layout()

# Save the graph for the final report and presentation
plt.savefig(folder / "question2_region_sales.png", dpi=150)
plt.show()

print("Question 2 analysis complete.")
