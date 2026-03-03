# Python_Data_Analysis_sample
This project analyzes Iowa liquor sales data using Python (Pandas, Matplotlib). The goal is to clean the dataset, identify the most popular item per zip code, and calculate the market share of top stores, highlighting key market trends through clear data visualizations.



Iowa Liquor Sales Analysis
Project Description
This project analyzes a comprehensive dataset detailing liquor sales in the State of Iowa, USA, for the years 2012-2020. The purpose of this Python script is to clean the data, analyze it, and visualize key market trends, focusing on specific core objectives.

Core Objectives
This analysis focuses on solving two main business requirements:
•	1. Most Popular Item: Identifies the item with the highest sales volume (in terms of bottles sold) for each specific zip code.
•	2. Store Sales Share: Calculates the percentage market share of each store based on total sales revenue (in dollars) across the entire dataset.

Workflow & Technical Steps
1. Data Preparation and Cleaning
•	Dropped missing values (NaN) and removed duplicate records to ensure data accuracy.
•	Standardized text data (city, county, category name, vendor name) by converting all strings to uppercase to prevent inconsistencies.
•	Converted the "date" column into a proper Datetime format for potential time-series analysis.
2. Data Analysis
•	Utilized the Pandas groupby function to aggregate sales data by zip code and item number.
•	Sorted the results to extract and display the Top 5 most popular items per area.
•	Calculated each store's sales percentage by dividing individual store revenue by the overall total revenue of the dataset.
3. Data Visualization
•	Horizontal Bar Chart (Sales per Area): Displays the volume of bottles sold for the top 10 zip codes.
•	Scatter Plot: Illustrates the relationship between the number of bottles sold and specific zip codes.
•	Horizontal Bar Chart (Store Market Share): Presents the Top 10 stores based on their percentage share of the total revenue, using an inverted Y-axis for better readability.

Prerequisites
To run this code, the following Python libraries are required:
•	pandas (for data manipulation and analysis)
•	matplotlib (for generating data visualizations)
•	openpyxl or xlrd (for reading .xlsx Excel files)

How to Run
1.	Open the Python script in your preferred IDE (e.g., VS Code, PyCharm, Jupyter).
2.	Ensure that the "finance_liquor_sales.xlsx" file is located in the correct directory. If necessary, update the file path in the pd.read_excel() function.
3.	Run the script. The analytical results will be printed in the console, and the visualization charts will open automatically.

