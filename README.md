# Iowa-Alcohol-Sales-Analysis-ENGR-315
## Created by: Lucas Colonna, Abby Molloy, and Kevin Kabasele

## Motivation For This Analysis
The following is an analysis of a dataset containing alcohol purchases in stores with Class E liquor licenses in the state of Iowa. The link to the website containing the research is conducted is:
[State of Iowa - Iowa Liquor Sales, 2021](https://catalog.data.gov/dataset/iowa-liquor-sales-2021?from_hint=eyJxIjoiTGlxdW9yIn0%3D)
This data was collected through inventory tracking and in-store record-keeping that is reported to the government. The contents of this file are every alcohol purchase that was made sorted by the day it was made, then by county. This information can be used to determine how citizens of Iowa spend their weekends or time celebrating, what they prefer to drink, and how much it costs them to do so. Using this information, we can answer the following questions:

### 1. What type of alcohol is the most popular in each region of Iowa and what volume/cost was purchase 
### 2. What county spends the most money on alcohol and how does the region within the state affect the number of sales? 
### 2B. What location factors like distance from the urban capital of the state as well as store count affect purchases?
### 3. To what degree do celebrations/holidays affect alcohol sales in Iowa?

Our motivation for this assignment is rooted in entertainment and speculation. Some members of our team actively indulge or know others who indulge in the occasional alcoholic beverage, so we wanted to see how people across the country enjoy the same activity.

## Data Overview and Implementation Details
The data our team used for this analysis mentioned in the previous sections contained multiple columns of location and purchase data. This included the store name and its town, county, and fips number. For the orders themselves, each order was its own row that contained the invoice ID, alcohol type, brand, manufacturer, cost, volume, and number of bottles. A sample from this csv can be seen below. This sample seen is a filtered version of the CSV that contains only the data from each row that we used. Columns like invoice ID, fips number, store IDs were cut from this image as they were not used in this analysis. This filtering is intended to make ethe CSV easier to follow:


<img width="1946" height="619" alt="image" src="https://github.com/user-attachments/assets/75d11aca-5fd7-47a2-be00-531a261d315b" />

The next step that most of our questions used was the establishment of regions in the state of Iowa using a list of counties. We looked at a map of Iowa and grouped together the counties based on their location on the map. The counties in central region were determined by Des Moines and the distance each county was from it as well as its geographic similarity. The regions and counties are as organized as follows:
   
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

### Question 1:
The first question, the CSV file was read and data from each invoice was assigned to a region. From there, new lists were created within each region that contained different liquor types. The types of liquor counted for was predetermined in the following list seen below. This list set key words that the program looked for while setting parameters that prevented the program from misinterpreting words that contain similar characters. For example, gin was established to require it being its own word so that something like "ginger liquer" didn't count towards gin because it contained "gin."


<img width="852" height="350" alt="image" src="https://github.com/user-attachments/assets/46627f00-7448-44c8-b62c-388ade13c43e" />


With these lists established, the program added the sales data from each invoice that matched the requirements of each lists like costs and volume of liquor per sale. In the data for each region, the sales data for each liquor type was compared to one another to select the most popular liquor for each region. Then the program took the sales data from each region and liquor type and totaled it to get the overall most popular by cost and volume.

### Question 2:
For the second question, we used the processed county sales data from 2021 and assigned each county to one of the five regions using the get_region() function and the Python dictionary created earlier. We then used the groupby() method along with the sum() and mean() functions to calculate the total sales and average sales per county for each region. The counties were also sorted by total sales to identify the highest-selling county.

To further analyze the results, we performed a Welch's t-test to determine whether Central Iowa's average county sales were significantly different from the other four regions combined. We then compared Central Iowa's average with and without Polk County to see how much that county influenced the regional average. Finally, we used Matplotlib to create a bar graph comparing the average county sales across all five regions.

### Question 2B:
The second part of the second question involves a multivariate linear regression and a new data set. This is a Gazetteer file obtained from the U.S. government records. The contents of this file are the counties of each state and there longitudinal and latitudinal coordinates. A sample of that data set is shown below. This file needed to be implemented differently by adding sep="\t" to the end of the pd.read_csv function, as it contained tab separated values as opposed to comma separated values. The urban center is then determined by averaging out all of the longitude and latitude points for counties in the central region. The next step was taking the longitude and latitude data from each county and convert it into distance from the urban center. This was achieved using the haversine equation which is also seen below.
<br>
<br>
Haversine Formula:
<br>
<img width="768" height="140" alt="image" src="https://github.com/user-attachments/assets/2bea277b-bd8d-408b-9692-4d62af5d181c" />

Gazetteer File Sample:
<img width="800" height="267" alt="Gazett" src="https://github.com/user-attachments/assets/5318e141-ea2f-4451-b1c7-d88a2a0dff77" />

From there, the regression model can be formed. The variables used for this regression model are region the county is located, number of stores in each county, and finally distance from the urban center the county is located. The sales data totals were added up for each county and determined how many stores were in the area by ignoring repeated names from each sale. The table was then created by plotting the sales of each county on the y-axis and the distance away from the center on the x-axis.

### Question 3:
The third question will focus mostly on the date of the data. A trend line will be created based on increase in sales per day across the entire year. Times of the year will be sorted by their holiday season associated (i.e. Christmas season in December and graduation season in June).


## Results of the Analysis
### Question 1: 
After splitting the regions into categories seen above, we found each regions drink of choice. the central region's favorite drink through how the citizens spend their money is Whiskey with $49187078.33 spent throughout the year. The most popular drink by volume is vodka, with a volume of 2686978.35 liters. The states preference for vodka is mostly consistent across the board with only counties not specified to a region preferring spiced rum. The top three liquor choices for the state are whiskey, vodka, and liqueur by both price and volume. The entire output of the data can be seen in the output below:

Most Popular by Sales Money

Central | whiskey | 49187078.33 dollars

Northeast | whiskey | 35094068.24 dollars

Northwest | whiskey | 16852576.97 dollars

Southeast | whiskey | 26762512.4 dollars

Southwest | whiskey | 9313622.56 dollars

unknown | rum | 17175.6 dollars

<br>

Most Popular by Sales Volume

Central | vodka | 2686978.35 liters

Northeast | vodka | 2058291.79 liters

Northwest | whiskey | 961746.42 liters

Southeast | vodka | 1518228.18 liters

Southwest | whiskey | 454773.2 liters

unknown | rum | 1118.25 liters

<br>

Top Three Overall Drinks by Sales Money

1 | whiskey | 137220025.59 sales_dollars

2 | vodka | 92319665.76 sales_dollars

3 | liqueur | 65200272.9 sales_dollars

<br>

Top Three Overall Drinks by Sales Volume

1 | vodka | 7493514.91 sales_liters

2 | whiskey | 6526822.16 sales_liters

3 | liqueur | 3326351.5 sales_liters
<br>

### Question 2:
Our results showed that Polk County had the highest liquor sales in Iowa, with a total of approximately $99.03 million in 2021. When comparing the five regions, Central Iowa had the highest total liquor sales at approximately $151.92 million, followed by Northeast Iowa at $115.70 million and Southeast Iowa at $84.20 million. Northwest Iowa had approximately $49.23 million, while Southwest Iowa had the lowest total at $27.02 million. We also compared average sales per county to account for the different numbers of counties in each region. Central Iowa had the highest average at approximately $9.50 million per county, while Southwest Iowa had the lowest at approximately $1.69 million per county.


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


### Question 2B
To continue on how county affects purchases, our team did a further deep dive into how different aspects of the region affects drink purchases. Using a multivariate linear regression model, we compared the effects of distance of each county to the central capital of the state, the direction that distance is, and the amount of liquor stores in each county. The way that distance from the center was found was by using a Gazetteer file that contains the longitude and latitude data for each county. The location data was then plugged into the Haversine formula seen below to convert the differences in longitude and latitude to a distance in km. The weighted regressions are seen below. From this, we can determine that From the Regression we can see that urban distance does not matter as much as it is being in the urban county itself. There is a slight downtrend between 0 and 100 but remains generally flat not counting the clear outliers which are counties with higher populations. Each model carries a very similar shape.

Regression Plots:
<img width="2000" height="533" alt="image" src="https://github.com/user-attachments/assets/9d7ea560-e7ed-4455-8bc4-e2a73f74bd7e" />

### Question 3
Through a percent lift, T-test, and peak day analysis, it was determined that there may be a very small increase in alcohol sales in the weeks prior to holidays, however, from the T-test we can see that the difference is NOT statistically significant. When plotting the sales each day, the sales on holidays, and the daily sales during the week prior to each holiday, the holiday weeks do not appear distinct from any other weeks, and on some of the holidays the sales were zero, which likely corresponds with store closure due to the holiday. The only holiday (from the selected ones for this project) that had a significant rise in purchases was Cinco de Mayo. There were some gaps in the data, for example there was no data point for the Superbowl. The holidays that had zero sales were Independence Day, Halloween, and Thanksgiving. It is assumed that the stores were closed on these dates. When plotting the average of the holiday week (7 days leading up to the holiday) against the daily sales we can see that those data points are all above the average sales. The printed results from the code and the graphs are shown below.

<img width="1198" height="507" alt="Screenshot 2026-12-05 195250" src="https://github.com/user-attachments/assets/bf0ba2d4-c414-4699-a6ef-d9bc0c8fb9b4" />

 <img width="500" height="250" alt="Figure_1" src="https://github.com/user-attachments/assets/2d07103d-60cb-4fa1-a54a-9dce31f66acb" />
 <img width="500" height="250" alt="Figure_2" src="https://github.com/user-attachments/assets/ceea413d-d02f-49f1-aa0c-d16c09994f95" />
 <img width="500" height="250" alt="Figure_3" src="https://github.com/user-attachments/assets/d5df09dd-92b7-4a0e-8d78-4f2a61a22506" />

## Conclusions from the Analysis
### Question 1: 
The results of Question 1 followed our team's prediction. The central region of Iowa having the most sales revenue was predicted due to it being one of the few majorly Urban areas of the generally rural state. We predicted that whiskey was going to be the most popular due to its general popularity in rural parts of America. Seeing the results of this analysis, our prediction is correct, but it is not the most popular by liquid volume which is taken over by vodka in three of the five regions. From this we can determine that although whiskey is what the population of Iowa wants to put their money into, vodka is still very popular and is drank with greater volume in most regions. This can be attributed to whiskey being generally more expensive than vodka. An addition to this question can include the average price per bottle sold of each liquor. This will further show how the disparity between the popularity by price and popularity by volume. For example, the east buys more volume of Vodka but pays more for whiskey, so we would be able to determine by how much more per bottle the citizens in this region are spending.

### Question 2: 
Our results showed that Polk County had the highest liquor sales in Iowa, while Central Iowa had the highest regional average. However, removing Polk County caused Central Iowa's average to drop by approximately 63%, showing how much one county influenced the results. Our Welch's t-test also found no statistically significant difference between Central Iowa and the other regions (p = 0.32606). Overall, this showed us that regional sales averages can be heavily influenced by individual counties, and additional population data would help explain these differences.

### Question 2B:
From the linear regression, we found that distance from the urban center of the state does not play a major role in the number of sales. The number of stores in the county significantly affected the sales numbers of that state while the distance did not play as severe of a role. What did end up playing a role is the number of stores in the county. There was a positive correlation between store count and number of sales per county meaning that the more stores there were, the more sales were recorded in the area. Further actions for this question can include deterring the amount of alcohol spend per person in a county and using that to grade the alcohol sales due to population statisitcs and number of stores dominating the linear regression. This will account for the population disparity bewteen the more urbanized counties from the rural ones.

### Question 3:
From the results, we can determine that on the day of the holidays, the sales were average or zero depending on whether the store was open, and the weeks leading up to the holiday had above average sales. This follows our predictions as people typically stock up on alcohol the week before the holiday and any parties they may be hosting. From the tests run, the sales on the holidays are not significantly larger than the average day but there may be a trend in the weeks before holidays.

### Disclaimer:
Considering that the data set our team used for this analysis is from 2021 and alcohol is generally associated with social events, the global scene most likely played a role in the result our team gathered. COVID-19 was at its height in North America in 2021 which led to a shutdown of the country during that time. This means that social gatherings, going out to social spaces, and celebrations were limited at the time. Considering that alcohol is purchased for social gathering, our data may not be correlated to data found in 2026, when this analysis was performed. As a result, further actions for this data set should have a comparison of the result from this data set to the results fo a data set from before and after COVID-19 shutdowns.

## Actions Needed
All data processed in the programs are completed using a single csv data file. If multiple files are used like in this project, functions are used to splice the csv files together.

For Question 1: 
- Open the Question_1.py
- Import the CSV file paths in an array in the path variable and splice then together into one large CSV file. The splice can be skipped if one csv file is used.
- Counties are sorted into 5 regions with a sixth category for any county or location that was not categorized.
- Find a census file for the year you want to analyze and input it in the Census_data variable
- Run the file

For Question 2: 
- Open `Project Work/Question_2.py`.
- Run the program using `Data/Processed Data/county_totals_2021.csv`.
- The program assigns counties to five regions and excludes unknown counties.
- It calculates regional sales, performs a Welch's t-test, and compares Central Iowa with and without Polk County.
- The program generates `question2_region_sales.png`.

For Question 2B:
- Find and download a relevant Gazetteer file
- Import it into the Census_data variable with a relevant path
- Import the CSV file data with a relevant path
- Run the Program

For Question 3:
- Open Question_3.py
- Import csv and extract "ordered_on," and "sales_liters" data
- Make a list of "relevant" holidays
- Run the program
- Ensure that any data gaps or holiday week periods do not run over the edges of the data provided

## Self-Reflection:

### Kevin Kabasele

Throughout this project, I learned a lot about working with large datasets and using Python to analyze information. One of the biggest challenges was organizing the data and making sure everything was accurate, especially after discovering duplicate information in some of the original files. If I were to do this project again, I would spend more time preparing and checking the data earlier.

For my part of the project, I focused on comparing liquor sales across Iowa counties and regions. What surprised me most was how much Polk County influenced Central Iowa's average sales. Using a t-test also helped me understand that a large difference between averages doesn't always mean the difference is statistically significant.

Overall, I feel much more confident using Python, Pandas, and statistical methods than I did at the beginning of the semester. I've improved at troubleshooting problems and interpreting results rather than just getting the code to run. The assignments helped prepare me for this project, although more real-world examples of statistical testing would have been helpful.

### Lucas Colonna

   The main takeaways from this project was that freedom can often lead to difficulty finding a place to start. As more of the project was complete and direction became clearer, I found that the pace at which it was completed increased substantially. I also learned to accept that a hypothesis can be wrong. Although my linear regression disproved my theory, I learned that the outcome is equally as useful than if it were correct. 

 If I were to approach this assignment differently, I would have considered global events at the time. During my team’s presentation, the moderator made it known that a potential reason our analyses were not following our hypothesizes on alcohol sales popularity and volume was due to the COVID-19 shutdown of the country during that year. That was not considered when the analyses were being performed, but most likely severely impacted the data we analyzed. If I were to do it over again, I would have used a data set from a different year, but as a question, use COVID-19 era data and compare the sales from before the shutdown, during the shutdown, and after to see how it was affected. This would make a very interesting point in the analysis, and I believe it was a missed opportunity.

In conclusion, I learned much over the span of this project, whether it is about our data, or my skills as a student. I look forward to taking these skills and applying them to the problems I face in the future. 


### Abigail Molloy

The process of this project was fairly straightforward, after processing the data initially it was not terribly difficult to complete the analysis of our three questions. These were a few issues I ran into throughout the process but each one was straightforward to diagnose and fix, for example when I realized that the sales on the actual holiday dates were likely zeros due to store closures. 

One thing that I would do differently would be to do more research on what types of stores are included in this data and what their hours are to see if there is a more accurate was to compare holiday weeks to regular weeks, as the similarity in sales could be partially contributed to the reduced store hours. I think there may also be a more clean way of graphing the data than the approach that I took. 

I do feel better about my skills after completing this project. The most difficult component of this class for me was loading and parsing the data and navigating the data paths. The logic of answering the questions was interesting but fairly intuitive. I think that semester was difficult for me due to some personal health challenges but I am happy with the amount of work I was able to put forwards. The only thing that I wish I had more guidance in would be the data paths and file parsing. I still feel a bit lost on that but with access to the internet this is a challenge I will be able to overcome in the future.


## References/Source files:

[1] I. Я. Newb, “Loop through sub folders in a directory and import specified columns from .CSV files,” Stack Overflow, Feb. 23, 2018. Accessed: Dec. 6, 2026. [Online]. Available: https://stackoverflow.com/questions/48940448. Stack Overflow

[2] Emi OB, “How to group columns and sum them, in a large CSV?” Stack Overflow, Feb. 8, 2022. Accessed: Dec. 6, 2026. [Online]. Available: https://stackoverflow.com/questions/71034664. Stack Overflow

[3] luci5r, “How to compare (diff) two large CSV files where order does not matter,” Stack Overflow, Aug. 28, 2023. Accessed: Dec. 6, 2026. [Online]. Available: https://stackoverflow.com/questions/76994702. Stack Overflow

[4] U.S. Census Bureau, “2021 Gazetteer Files.” Accessed: Dec. 6, 2026. [Online]. Available: https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.2021.html#list-tab-264479560. census.gov

[5] Python Software Foundation, “re — Regular expression operations,” Python Documentation. Accessed: Dec. 6, 2026. [Online]. Available: https://docs.python.org/3/library/re.html. Python 3.15.2 documentation

[6] F. Walter, “The ultimate showdown: Whisky vs vodka – which is the best?” FlavoryCooking, Feb. 20, 2025. Accessed: Dec. 6, 2026. [Online]. Available: https://flavorycooking.com/which-is-best-whisky-or-vodka/. FlavoryCooking

[7] “How to calculate distance between two latitude-longitude points (WGS84): Haversine formula, kilometers, and relative accuracies explained,” W3Tutorials.net, updated Jul. 23, 2026. Accessed: Dec. 6, 2026. [Online]. Available: https://www.w3tutorials.net/blog/calculate-distance-between-two-latitude-longitude-points-haversine-formula/. w3tutorials.net

[8] V. Durvasula, “Haversine formula for calculating GPS distances,” AskPython, Oct. 2, 2026. Accessed: Dec. 6, 2026. [Online]. Available: https://www.askpython.com/python/examples/calculate-gps-distance-using-haversine-formula. AskPython

[9] pandas development team, “pandas.DataFrame.groupby,” pandas Documentation. Accessed: Dec. 6, 2026. [Online]. Available: https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.groupby.html.
