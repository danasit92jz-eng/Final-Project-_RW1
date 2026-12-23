# Final-Project-_RW1
# COVID-19 Data Analysis and Visualization Using Python
## Project Overview
This project focuses on analyzing and visualizing COVID-19 data using Python. It uses three datasets containing confirmed cases, deaths, and recovered cases from different countries.
The project performs data loading, data understanding, data cleaning, mathematical operations, country-wise analysis, and data visualization.
The results are presented using different graphs and charts to make the analysis easy to understand.
## Objectives
- Analyze COVID-19 data from different countries.
- Calculate total confirmed cases, deaths, and recovered cases.
- Understand and clean the dataset.
- Perform mathematical and statistical operations.
- Compare COVID-19 cases across countries.
- Identify countries with the highest and lowest confirmed cases.
- Create different graphs for data visualization.
- Save generated graphs as PNG images.
## Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- OS Module
## Dataset Sources
The datasets are downloaded from Johns Hopkins University:
GitHub Repository: https://github.com/CSSEGISandData/COVID-19
Three CSV files are used:
1. `time_series_covid19_confirmed_global.csv`
2. `time_series_covid19_deaths_global.csv`
3. `time_series_covid19_recovered_global.csv`
## Project Structure
```text
COVID-19-Data-Analysis/
 file1.py
 time_series_covid19_confirmed_global.csv
 time_series_covid19_deaths_global.csv
 time_series_covid19_recovered_global.csv
Graphs/
    01_Confirmed_Cases.png
    02_Deaths.png
    04_COVID_19_Line_Chart.png
    05_Top_5_Countries_Pie.png
    06_Daily_Cases_Histogram.png
    08_Confirmed_vs_Deaths.png
```
The Graphs folder is created automatically when the program runs.
## Project Modules
### 1. Dataset Loading
- Read three CSV files using Pandas.
- Load confirmed, deaths, and recovered datasets.
### 2. DataFrame Creation
- Create separate DataFrames for all three datasets.
- Display the first five records.
- Check dataset shape and column information.
### 3. Data Understanding
- Display first five and last five records.
- Display random records.
- Check rows and columns.
- Identify column names and data types.
- Generate statistical summaries.
- Check missing values and duplicate records.
- Check unique values and memory usage.
### 4. Data Cleaning
- Create copies of original DataFrames.
- Identify missing values.
- Handle missing values using `fillna()`.
- Replace missing Province/State values with "Not Specified".
- Identify and remove duplicate records.
- Verify cleaned datasets.
### 5. Mathematical Operations
- Calculate total cases.
- Calculate average cases.
- Find maximum and minimum values.
- Calculate standard deviation and variance.
- Calculate median and count.
- Perform cumulative sum.
- Calculate differences and percentage changes.
### 6. Country-wise Analysis
- Calculate country-wise confirmed cases.
- Calculate country-wise deaths.
- Calculate country-wise recovered cases.
- Identify top 10 countries.
- Find countries with maximum and minimum confirmed cases.
- Perform India and USA analysis.
- Calculate death and recovery percentages.
### 7. Data Visualization
The project creates the following visualizations:
1. Bar Chart – Top 10 Confirmed Cases.
2. Bar Chart – Top 10 Deaths.
3. Line Chart – COVID-19 Cases Over Time.
4. Pie Chart – Top 5 Countries.
5. Histogram – Daily New Confirmed Cases.
6. Heatmap – Top 10 Countries Over Time.
7. Scatter Plot – Confirmed Cases vs Deaths.
All generated graphs are saved in PNG format inside the Graphs folder.
### 8. Final Conclusion
The project helps understand COVID-19 trends, country-wise comparisons, and statistical information through data analysis and visualization.
## Python Libraries Installation
Install the required libraries using CMD:
```bash
pip install pandas
pip install matplotlib
pip install seaborn
pip install numpy
```
## How to Run the Project
**Step 1:** Download or clone this repository.
**Step 2:** Keep all three CSV files and `file1.py` in the same project folder.
**Step 3:** Install the required Python libraries.
**Step 4:** Open `file1.py` in Python IDLE.
**Step 5:** Press F5 to execute the program.
**Step 6:** View the analysis results in the Python Shell.
**Step 7:** Open the Graphs folder to view the saved visualizations.
## Expected Output
After successful execution, the program displays:
- Dataset information.
- Data cleaning results.
- Mathematical calculations.
- Country-wise COVID-19 analysis.
- Statistical summaries.
- Different data visualization graphs.
## Learning Outcomes
Through this project, we learn:
- Working with real-world datasets.
- DataFrame creation and manipulation.
- Data cleaning techniques.
- Statistical and mathematical operations.
- Grouping and sorting data.
- Country-wise data analysis.
- Data visualization using Matplotlib and Seaborn.
- Saving graphs as image files.
## Author
**Dipali Savaliya**
## Project Type
Python Data Analysis and Visualization Project

# Output:
<img width="973" height="551" alt="image" src="https://github.com/user-attachments/assets/39932fca-ae26-4217-a0b4-787c81db80da" />
<img width="900" height="580" alt="image" src="https://github.com/user-attachments/assets/71425e73-b0dc-49ff-b113-06df0a98e8bc" />
<img width="787" height="664" alt="image" src="https://github.com/user-attachments/assets/23e024e2-45b4-43ba-9c33-cfc45931ad68" />
<img width="829" height="665" alt="image" src="https://github.com/user-attachments/assets/454e07e8-d79d-46cc-9b5b-081758704db0" />
<img width="725" height="665" alt="image" src="https://github.com/user-attachments/assets/5c488b78-f589-4995-ab59-993f8342f46c" />
<img width="871" height="632" alt="image" src="https://github.com/user-attachments/assets/f1280b3c-eab5-4c6d-a4ff-389b3b281446" />
<img width="790" height="586" alt="image" src="https://github.com/user-attachments/assets/e5996a28-89e4-4348-a1a2-22de49c1088a" />
<img width="808" height="661" alt="image" src="https://github.com/user-attachments/assets/4ba0c0e7-5a2d-4160-89c9-9cf122dd91e5" />
<img width="903" height="634" alt="image" src="https://github.com/user-attachments/assets/6f488e91-9444-4ae1-b6e5-280cc608ee13" />
<img width="907" height="662" alt="image" src="https://github.com/user-attachments/assets/1a736912-5ec8-4a8e-a2a9-ae404f352959" />
<img width="914" height="563" alt="image" src="https://github.com/user-attachments/assets/ec5f3913-8e81-4ef8-ab3c-8efaba5bbb64" />
<img width="919" height="637" alt="image" src="https://github.com/user-attachments/assets/1450463f-ea10-4483-a6f3-2bc150259b04" />
<img width="829" height="567" alt="image" src="https://github.com/user-attachments/assets/5604f66a-a68e-4124-ae8c-20fb3ad87534" />
<img width="854" height="661" alt="image" src="https://github.com/user-attachments/assets/f4ee8745-dad4-4649-b6a6-3c96c644a66c" />
<img width="784" height="649" alt="image" src="https://github.com/user-attachments/assets/1031c878-ac54-47fd-b4c7-d3998bce4a3f" />
<img width="930" height="634" alt="image" src="https://github.com/user-attachments/assets/6984137a-fed2-4a1e-a2f8-5bdcec9cdbd7" />
<img width="788" height="632" alt="image" src="https://github.com/user-attachments/assets/5482bdd7-014a-41ab-908b-0723b9778556" />
<img width="800" height="622" alt="image" src="https://github.com/user-attachments/assets/e7d05bca-6d16-40ac-9f7e-3e8aa79a6ba1" />
<img width="895" height="268" alt="image" src="https://github.com/user-attachments/assets/dc5a1bbb-1aea-4418-8de8-76df46e3175e" />
<img width="3570" height="1765" alt="01_Confirmed_Cases" src="https://github.com/user-attachments/assets/9b043b91-4525-4be4-bc41-a19b7e35510e" />
<img width="3570" height="1765" alt="02_Deaths" src="https://github.com/user-attachments/assets/5b647c16-e064-4c79-ab82-d2f81118381b" />
<img width="4170" height="1765" alt="04_COVID_19_Line_Chart" src="https://github.com/user-attachments/assets/e0498fd6-f26c-4440-911f-db81de6ab41a" />
<img width="1966" height="1971" alt="05_Top_5_Countries_Pie" src="https://github.com/user-attachments/assets/8510c982-1fa2-4a08-8ade-e37d06f3a077" />
<img width="3797" height="2066" alt="06_Daily_Cases_Histogram" src="https://github.com/user-attachments/assets/b79ac2d2-bf78-45a3-bd93-e6b74fa4983b" />
<img width="2970" height="1765" alt="08_Confirmed_vs_Deaths" src="https://github.com/user-attachments/assets/ba15ce59-af08-4635-878c-4452570c2a0d" />

