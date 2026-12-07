# Import libraries
import numpy as np
import pandas as pd
import re as re

# Load in CSV files
separated = ['../sales_data/iowa_liquor_sales_2021_1.csv', '../sales_data/iowa_liquor_sales_2021_2.csv', 
             '../sales_data/iowa_liquor_sales_2021_3.csv', '../sales_data/iowa_liquor_sales_2021_4.csv', 
             '../sales_data/iowa_liquor_sales_2021_5.csv']

complete_data = pd.concat((pd.read_csv(f) for f in separated), ignore_index = True)

#Test CSV load
# print('test')
# print(complete_data.head())

# Sort data into region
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

# sorts data and checks if couties exist in a region
county_to_region= {}
for region, counties in regions.items():
    for c in counties:
        county_to_region[c.upper()] = region

def get_region(county):
   
   county = str(county).upper().strip() # Standardizes data to keep values consistent

   # Check if the county exists in the county_to_region dictionary and return the corresponding region
   if county in county_to_region:
       return county_to_region[county]
   
   return "unknown"

# Add a new column to the complete_data DataFrame that contains the region for each county
complete_data["region"] = complete_data["county_name"].apply(get_region)

print()


### Question 1: What type of alcohol is the most popular in each region of Iowa and what volume/cost was purchased? ###


# Gives a list of words / phrases that are used to identify the type of alcohol in a category name. 
# By using the re library, find the type of alcohol in a category name even if the category name is not an exact match.
liquor_keywords = {
    "premixed": r"cocktail|rtd|premix",
    "liqueur":  r"liqueur|schnapps|cordial|amaretto|triple sec",
    "whiskey":  r"whisk|bourbon|scotch|\brye\b",
    "vodka":    r"vodka",
    "rum":      r"\brum",
    "tequila":  r"tequila|mezcal",
    "gin":      r"\bgins?\b",
    "brandy":   r"brand(y|ies)|cognac",
    "beer":     r"beer|lager",
    "wine":     r"\bwines?\b",
    "cider":    r"cider",
    "mead":     r"\bmead\b",
}

# Turns liquyor type names like "American Vodka" into "vodka" also adds a "other" category for items that don't match
def get_liquor_type(category):

    category = str(category).lower().strip()    # Standardizes data to keep values consistent

    # Check each liquor type and see if the category name matches any of the keywords for that type
    for liquor_type, pattern in liquor_keywords.items():
        if re.search(pattern, category):
            return liquor_type

    return "other"

# Only looks up each different category once (much faster than checking every row)
type_lookup = {c: get_liquor_type(c) for c in complete_data["category_name"].unique()}
complete_data["liquor_type"] = complete_data["category_name"].map(type_lookup)

# Puts all rows of the same region and alc type into a group wuhile sum adds the dollars and liters in each group

def sort_type(data):

    # Taking the complete data and grouping it by region and liquor type, then summing the sales dollars and liters for each group
    totals = complete_data.groupby(["region", "liquor_type"])[["sales_dollars","sales_liters"]].sum()
    totals = totals.reset_index() # Resets the index of the DataFrame to make "region" and "liquor_type" regular columns instead of index levels

    return totals

def find_top_price(totals, column):

    # For each region, find the liquor type with the highest sales dollars and print it
    for region in totals["region"].unique():

        rows = totals[totals["region"] == region]   # Get all rows for the current region
        rows = rows.sort_values(column, ascending = False) # Sort the rows by the specified column (sales_dollars) in descending order
        top = rows.iloc[0]  # Get the first row (the one with the highest sales dollars)

        print(region, "|", top["liquor_type"], "|", round(top["sales_dollars"], 2), "dollars")
        
    return


def find_top_volume(totals, column):

    # The same thing as previous function but for sales liters instead of sales dollars
    for region in totals["region"].unique():
        rows = totals[totals["region"] == region]
        rows = rows.sort_values(column, ascending = False)
        top = rows.iloc[0]
        print(region, "|", top["liquor_type"], "|", round(top["sales_liters"], 2), "liters")
        
    return


totals = sort_type(complete_data)

print("Most Popular by Sales Money")
find_top_price(totals, "sales_dollars")

print()

print("Most Popular by Sales Volume")
find_top_volume(totals, "sales_liters")

print()

### Getting Top Three Overall Drinks ###

def find_top_three(totals, column):

    # Group by liquor type and sum the sales dollars and liters for each type
    overall = totals.groupby("liquor_type")[["sales_dollars","sales_liters"]].sum()
    overall = overall.reset_index()
    overall = overall.sort_values(column, ascending = False)

    # Print the top three overall drinks by the specified column (sales_dollars or sales_liters)
    rank = 1
    for _, row in overall.head(3).iterrows():
        print(rank, "|", row["liquor_type"], "|", round(row[column], 2), column)
        
        # Stop at top 3
        rank += 1
        if rank > 3:
            break

    return

print("Top Three Overall Drinks by Sales Money")
find_top_three(totals, "sales_dollars")
print()
print("Top Three Overall Drinks by Sales Volume")
find_top_three(totals, "sales_liters")
print()
