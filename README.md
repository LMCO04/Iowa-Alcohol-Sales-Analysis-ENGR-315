# Iowa-Alcohol-Sales-Analysis-ENGR-315
## Created by: Lucas Colonna, Abby Molloy, and Kevin Kabasele

## Motivation For This Analysis
The following is an analysis of a dataset containing alcohol purchases in stores with Class E liquor licenses in the state of Iowa. The link to the website containing the research is conducted is:
[State of Iowa - Iowa Liquor Sales, 2021](https://catalog.data.gov/dataset/iowa-liquor-sales-2021?from_hint=eyJxIjoiTGlxdW9yIn0%3D)
 This data was collected through inventory tracking and in-store record-keeping that is reported to the government. The contents of this file are every alcohol purchase that was made sorted by the day it was made, then by county. This information can be used to determine how citizens of Iowa spend their weekends or time celebrating, what they prefer to drink, and how much it costs them to do so. Using this information, we can answer the following questions:

### 1. What type of alcohol is the most popular in each region of Iowa and what volume/cost was purchase and how does the distance from the urban center of the state affect purchases?
### 2. What county spends the most money on alcohol and how does the region within the state affect the number of sales?
### 3. To what degree do celebrations/holidays affect alcohol sales in Iowa?

## Implementation Details
Each purchase that was recorded on the csv file contains the date of purchase, location data, sales data, and product information.
For the first question the location data and product information will be summed up for each county in Iowa. 
For the second question. We will use the data from question 1 and find the county and region type to determine how much money was spent and what region type spends the most.
The third question will focus mostly on the date of the data. A trend line will be created based on increase in sales per day across the entire year. Times of the year will be sorted by their holiday season associated (i.e. Christmas season in December and graduation season in June).
Considering that there are no official "regions" of Iowa, our team grouped them by location on the map. The regions and counties are as organized as follows:
   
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

## Results of the Analysis
Question 1: After splitting the regions into categories seen above, we discovered that the region with the highest alcohol purchases was in the central region of Iowa. Their drink of choice through how the citizens spend their money is Vodka with $21712199.19 spent throughout the year. The most popular drink by volume is also vodka, with a volume of 1930560.83 liters. The states preference for vodka is mostly consistent across the board with only counties not specified to a region preferring spiced rum. The output of the data can be seen in the output below:

Most popular by money

Central | AMERICAN VODKAS | 21712199.15 dollars | 1930560.83 liters

Northeast | AMERICAN VODKAS | 17073972.67 dollars | 1606493.39 liters

Northwest | CANADIAN WHISKIES | 8421345.34 dollars | 614921.51 liters

Southeast | AMERICAN VODKAS | 12419139.75 dollars | 1185399.47 liters

Southwest | CANADIAN WHISKIES | 3585206.35 dollars | 206291.38 liters

unknown | SPICED RUM | 16780.5 dollars | 1086.75 liters

Most popular by volume

Central | AMERICAN VODKAS | 21712199.15 dollars | 1930560.83 liters

Northeast | AMERICAN VODKAS | 17073972.67 dollars | 1606493.39 liters

Northwest | AMERICAN VODKAS | 6754508.19 dollars | 639294.14 liters

Southeast | AMERICAN VODKAS | 12419139.75 dollars | 1185399.47 liters

Southwest | AMERICAN VODKAS | 3465706.98 dollars | 334891.54 liters

unknown | SPICED RUM | 16780.5 dollars | 1086.75 liters


Question 2: Our results showed that Polk County had the highest liquor sales in Iowa, with a total of approximately $99.03 million in 2021. When comparing the five regions, Central Iowa had the highest total liquor sales at approximately $151.92 million, followed by Northeast Iowa at $115.70 million and Southeast Iowa at $84.20 million. Northwest Iowa had approximately $49.23 million, while Southwest Iowa had the lowest total at $27.02 million. We also compared average sales per county to account for the different numbers of counties in each region. Central Iowa had the highest average at approximately $9.50 million per county, while Southwest Iowa had the lowest at approximately $1.69 million per county.


**Command-line Output**

<p align="center">
  <img src="https://github.com/user-attachments/assets/87263235-0de5-49cb-ba3c-ffa4303b148e" width="450" alt="Question 2 command-line results">
</p>

**T-Test**

To further investigate these differences, we performed a Welch's t-test comparing Central Iowa with the other four regions combined. Central Iowa was selected because it had the highest average sales during our initial analysis. 

Our null hypothesis (H0) was that the two groups had equal mean county sales, while the alternative hypothesis (H1) was that their means differed. We used a significance level of 0.05. 

The t-test produced a t-statistic of 1.0144 and a p-value of 0.32606. Since the p-value was greater than 0.05, we failed to reject the null hypothesis. This means we did not find enough statistical evidence to conclude that the two groups had different mean county sales. 

Another important finding was how much Polk County affected Central Iowa's average. When we removed Polk County from the calculation, Central Iowa's average dropped from $9.50 million to approximately $3.53 million. This was much closer to the $3.33 million average of the other four regions combined. 

**Command-line Output**

<p align="center">
  <img src="https://github.com/user-attachments/assets/56634356-7132-4772-9965-a8e18ea53efb" width="450" alt="Question 2 command-line results">
</p>

### Graph

<p align="center">
  <img src="https://github.com/user-attachments/assets/97b292bc-ead6-44ec-a6b0-3b25c84b22c2" width="400" alt="Average county liquor sales by region">
</p>

Question 3: Through a percent lift, T-test, and peak day analysis, it was determined that there may be a very small increase in alcohol sales in the weeks prior to holidays, however, from the T-test we can see that the difference is NOT statistically significant. When plotting the sales each day, the sales on holidays, and the daily sales during the week prior to each holiday, the holiday weeks do not appear distinct from any other weeks, and on some of the holidays the sales were zero, which likely corresponds with store closure due to the holiday. The only holiday (from the selected ones for this project) that had a significant rise in purchases was Cinco de Mayo. There were some gaps in the data, for example there was no data point for the Superbowl. The holidays that had zero sales were Independence Day, Halloween, and Thanksgiving. It is assumed that the stores were closed on these dates. When plotting the average of the holiday week (7 days leading up to the holiday) against the daily sales we can see that those data points are all above the average sales. The printed results from the code and the graphs are shown below.

<img width="1198" height="507" alt="Screenshot 2026-12-05 195250" src="https://github.com/user-attachments/assets/bf0ba2d4-c414-4699-a6ef-d9bc0c8fb9b4" />

 <img width="500" height="250" alt="Figure_1" src="https://github.com/user-attachments/assets/2d07103d-60cb-4fa1-a54a-9dce31f66acb" />
 <img width="500" height="250" alt="Figure_2" src="https://github.com/user-attachments/assets/ceea413d-d02f-49f1-aa0c-d16c09994f95" />
 <img width="500" height="250" alt="Figure_3" src="https://github.com/user-attachments/assets/d5df09dd-92b7-4a0e-8d78-4f2a61a22506" />

## Conclusions from the Analysis
Question 1: The result of question 1 was partially surprising. The central region of Iowa having the most sales revenue was predicted due to it being one of the few majorly Urban regions of the generally rural state. However, what is shocking is the choice of alcohol. We predicted that beer was going to be the most popular due to the cheap cost and high volume per dollar. On top of that, American Vodka was the overall pick for each region in the state rather than the data being dominated by one high population region. 

Question 2: Our results showed that Polk County had the highest liquor sales in Iowa, while Central Iowa had the highest regional average. However, removing Polk County caused Central Iowa's average to drop by approximately 63%, showing how much one county influenced the results. Our Welch's t-test also found no statistically significant difference between Central Iowa and the other regions (p = 0.32606). Overall, this showed us that regional sales averages can be heavily influenced by individual counties, and additional population data would help explain these differences.

Question 3: From the results, we can determine that on the day of the holidays, the sales were average or zero depending on whether the store was open, and the weeks leading up to the holiday had above average sales. This follows our predictions as people typically stock up on alcohol the week before the holiday and any parties they may be hosting. From the tests run, the sales on the holidays are not significantly larger than the average day but there may be a trend in the weeks before holidays.

## Actions Needed
All data processed in the programs are completed using a single csv data file. If multiple files are used like in this project, functions are used to splice the csv files together.

For question 1: 
- Open the Question_1.py
- Import the CSV file paths in an array in the path variable and splice then together into one large CSV file. The splice can be skipped if one csv file is used.
- Counties are sorted into 5 regions with a sixth category for any county or location that was not categorized.
- Find a census file for the year you want to analyze and input it in the Census_data variable
- Run the file

For question 2: 
- Open `Project Work/Question_2.py`.
- Run the program using `Data/Processed Data/county_totals_2021.csv`.
- The program assigns counties to five regions and excludes unknown counties.
- It calculates regional sales, performs a Welch's t-test, and compares Central Iowa with and without Polk County.
- The program generates `question2_region_sales.png`.


## References/Source files:
List all the references the group used for the project, including journal & conference papers, GitHub repositories, open-source files, etc.

Stack Overflow: Loop through sub folders in a directory and import specified columns from .CSV files:
https://stackoverflow.com/questions/48940448/loop-through-sub-folders-in-a-directory-and-import-specified-columns-from-csv-f

Stack Overflow: How to group columns and sum them, in a large CSV?
https://stackoverflow.com/questions/71034664/how-to-group-columns-and-sum-them-in-a-large-csv

Stack Overflow: How to compare (diff) two large CSV files where order does not matter
https://stackoverflow.com/questions/76994702/how-to-compare-diff-two-large-csv-files-where-order-does-not-matter

Census.gov: Gazetteer Census Files for Question 1
https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.2021.html#list-tab-264479560

## Progress Report
11/13
Currently the team is individually working on each of the three questions. Each memebr is practicing mutliple different strategies on how to splice together the csv files as well as sort them into regions.
Currently question 1 is complete by removing the headers and joining the csv files togther in the program. Then they are manually assigning each county to a region to answer the question. The answer to question 1 is in the "Results of the Analysis" portion of the README and the conclusions section was also updated accordingly.
Going forward, we aim to finalize and check each question, finish question 3, and reorganize the repository files to be more consistent across questions as well as reduce clutter when navigating through the repository.

The answer to question 2 was updated in Results, Conclusion, and action needed. 
