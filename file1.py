import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd
confirmed = pd.read_csv("time_series_covid19_confirmed_global.csv")
deaths = pd.read_csv("time_series_covid19_deaths_global.csv")
recovered = pd.read_csv("time_series_covid19_recovered_global.csv")

confirmed_df = pd.DataFrame(confirmed)
deaths_df = pd.DataFrame(deaths)
recovered_df = pd.DataFrame(recovered)

print("--------------------------------")
print("       DISPLAY DATAFRAMES")
print("--------------------------------")

print("\n*********************CONFIRMED DATAFRAME*************")
print(confirmed_df.head())
print("\n--- DEATHS DATAFRAME ---")
print(deaths_df.head())
print("\n--- RECOVERED DATAFRAME ---")
print(recovered_df.head())


print("--------------------------------")
print("         DATAFRAME SHAPE")
print("--------------------------------")
print("Confirmed:", confirmed_df.shape)
print("Deaths:", deaths_df.shape)
print("Recovered:", recovered_df.shape)

print("--------------------------------")
print("         COLUMN NAMES")
print("-----------------------------------------------------------------------------------------------------------------------------------------------------")
print(confirmed_df.dtypes)
print("-----------------------------------------------------------------------------------------------------------------------------------------------------")
print(deaths_df.dtypes)
print("-----------------------------------------------------------------------------------------------------------------------------------------------------")
print(recovered_df.dtypes)

print("==============================================================")
print("                           DATA UNDERSTANDING")
print("==============================================================")

print("\n--- First 5 Rows ---")
print(confirmed_df.head())
print("--------------------------------")
print(deaths_df.head())
print("--------------------------------")
print(recovered_df.head())
print("--------------------------------")
print("\n--- Last 5 Rows ---")
print(confirmed_df.tail())
print("--------------------------------")
print(deaths_df.tail())
print("--------------------------------")
print(recovered_df.tail())
print("--------------------------------")

print("\n--- Random 5 Rows ---")
print(confirmed_df.sample(5))
print("--------------------------------")
print(deaths_df.sample(5))
print("--------------------------------")
print(recovered_df.sample(5))
print("--------------------------------")

print("\n--- Dataset Shape ---")
print("Confirmed:", confirmed_df.shape)
print("--------------------------------")
print("Deaths:", deaths_df.shape)
print("--------------------------------")
print("Recovered:", recovered_df.shape)
print("--------------------------------")

print("\n--- Column Names ---")
print(confirmed_df.columns.tolist())
print("--------------------------------")
print(deaths_df.columns.tolist())
print("--------------------------------")
print(recovered_df.columns.tolist())
print("--------------------------------")

print("\n--- Data Types ---")
print(confirmed_df.dtypes)
print("--------------------------------")
print(deaths_df.dtypes)
print("--------------------------------")
print(recovered_df.dtypes)
print("--------------------------------")

print("\n--- Dataset Information ---")
confirmed_df.info()
print("--------------------------------")
deaths_df.info()
print("--------------------------------")
recovered_df.info()
print("--------------------------------")

print("\n--- Statistical Summary ---")
print(confirmed_df.describe())
print("--------------------------------")
print(deaths_df.describe())
print("--------------------------------")
print(recovered_df.describe())
print("--------------------------------")

print("\n--- Missing Values ---")
print(confirmed_df.isnull().sum())
print("--------------------------------")
print(deaths_df.isnull().sum())
print("--------------------------------")
print(recovered_df.isnull().sum())
print("--------------------------------")

print("\n--- Duplicate Records ---")
print(confirmed_df.duplicated().sum())
print("--------------------------------")
print(deaths_df.duplicated().sum())
print("--------------------------------")
print(recovered_df.duplicated().sum())
print("--------------------------------")

print("\n--- Unique Values ---")
print(confirmed_df.nunique())
print("--------------------------------")
print(deaths_df.nunique())
print("--------------------------------")
print(recovered_df.nunique())
print("--------------------------------")

print("\n--- Memory Usage ---")
print(confirmed_df.memory_usage(deep=True))
print("--------------------------------")
print(deaths_df.memory_usage(deep=True))
print("--------------------------------")
print(recovered_df.memory_usage(deep=True))
print("--------------------------------")


print("=========================================================================================================================================")
print("                                                 DATA CLEANING")
print("=========================================================================================================================================")

# Create Copy of Original DataFrames

confirmed_clean = confirmed_df.copy()
deaths_clean = deaths_df.copy()
recovered_clean = recovered_df.copy()


# Check Missing Values Before Cleaning

print("\n************************************Missing Values Before Cleaning *********************************************")

print("Confirmed:", confirmed_clean.isnull().sum().sum())
print("--------------------------------")
print("Deaths:", deaths_clean.isnull().sum().sum())
print("--------------------------------")
print("Recovered:", recovered_clean.isnull().sum().sum())
print("--------------------------------")

# Display Missing Values Column-wise

print("\n************************************Missing Values Column-wise ************************************")
print(confirmed_clean.isnull().sum())
print("--------------------------------")
print(deaths_clean.isnull().sum())
print("--------------------------------")
print(recovered_clean.isnull().sum())

# Handle Missing Values in Province/State
confirmed_clean['Province/State'] = (confirmed_clean['Province/State'].fillna("Not Specified"))
deaths_clean['Province/State'] = (deaths_clean['Province/State'].fillna("Not Specified"))
recovered_clean['Province/State'] = (recovered_clean['Province/State'].fillna("Not Specified"))

print("\n************************************Missing Values remove with fillna Column-wise ************************************")
print(confirmed_clean.isnull().sum())
print("--------------------------------")
print(deaths_clean.isnull().sum())
print("--------------------------------")
print(recovered_clean.isnull().sum())
# Check Duplicate Records
print("\n************************************ Duplicate Records Before Cleaning ************************************")
print("--------------------------------")
print("Confirmed:", confirmed_clean.duplicated().sum())
print("--------------------------------")
print("Deaths:", deaths_clean.duplicated().sum())
print("--------------------------------")
print("Recovered:", recovered_clean.duplicated().sum())
# Remove Duplicate Records
confirmed_clean = confirmed_clean.drop_duplicates()
deaths_clean = deaths_clean.drop_duplicates()
recovered_clean = recovered_clean.drop_duplicates()

# Check Data Types
print("\n************************************ Data Types After Cleaning ************************************ ")
print(confirmed_clean.dtypes)
print("--------------------------------")
print(deaths_clean.dtypes)
print("--------------------------------")
print(recovered_clean.dtypes)
print("--------------------------------")

# Check Missing Values After Cleaning
print("\n************************************Missing Values After Cleaning ************************************")
print("Confirmed:", confirmed_clean.isnull().sum().sum())
print("--------------------------------")
print("Deaths:", deaths_clean.isnull().sum().sum())
print("--------------------------------")
print("Recovered:", recovered_clean.isnull().sum().sum())
print("--------------------------------")

#Display Cleaned DataFrames
print("\n--- Cleaned Confirmed Data ---")
print(confirmed_clean.head())
print("--------------------------------")
print("\n--- Cleaned Deaths Data ---")
print(deaths_clean.head())
print("--------------------------------")
print("\n--- Cleaned Recovered Data ---")
print(recovered_clean.head())
print("--------------------------------")



print("============================================================================================")
print("                                     MATHEMATICAL OPERATIONS")
print("============================================================================================")

# Calculate Date-wise Total Cases
confirmed_daily = confirmed_clean.iloc[:, 4:].sum(axis=0)
deaths_daily = deaths_clean.iloc[:, 4:].sum(axis=0)
recovered_daily = recovered_clean.iloc[:, 4:].sum(axis=0)
#Create New DataFrame
math_df = pd.DataFrame({'Confirmed': confirmed_daily,'Deaths': deaths_daily,'Recovered': recovered_daily})
print("\n--- Mathematical DataFrame ---")
print(math_df.head())

#Calculate Daily New Cases
daily_new_df = math_df.diff()
#First date contains initial reported cases
daily_new_df.iloc[0] = math_df.iloc[0]
print("\n--- Daily New Cases ---")
print(daily_new_df.head())
#Total
print("\n--- Total ---")
print(daily_new_df.sum())
# Average
print("\n--- Average ---")
print(daily_new_df.mean())
# Maximum
print("\n--- Maximum ---")
print(daily_new_df.max())
#Minimum
print("\n--- Minimum ---")
print(daily_new_df.min())
#Standard Deviation
print("\n--- Standard Deviation ---")
print(daily_new_df.std())
#Variance
print("\n--- Variance ---")
print(daily_new_df.var())
#Median
print("\n--- Median ---")
print(daily_new_df.median())
#Count
print("\n--- Count ---")
print(daily_new_df.count())
#Cumulative Sum
cumulative_df = daily_new_df.cumsum()
print("\n--- Cumulative Sum ---")
print(cumulative_df.head())
#Difference
difference_df = math_df.diff()
print("\n--- Difference ---")
print(difference_df.head())
#Percentage Change
percentage_df = math_df.pct_change(fill_method=None) * 100
print("\n--- Percentage Change ---")
print(percentage_df.head())
# Statistical Summary
print("\n--- Statistical Summary ---")
print(daily_new_df.describe())


print("=========================================================================================================")
print("                                     COUNTRY-WISE ANALYSIS")
print("=========================================================================================================")
print("\n========== COUNTRY-WISE ANALYSIS ==========")

# Get Latest Date
confirmed_date = confirmed_clean.columns[-1]
deaths_date = deaths_clean.columns[-1]
recovered_date = recovered_clean.columns[-1]

#Country-wise Confirmed Cases
country_confirmed = confirmed_clean.groupby('Country/Region')[confirmed_date].sum()
print("\n--- Country-wise Confirmed Cases ---")
print(country_confirmed)

#Country-wise Deaths
country_deaths = deaths_clean.groupby('Country/Region')[deaths_date].sum()
print("\n--- Country-wise Deaths ---")
print(country_deaths)

#Country-wise Recovered Cases
country_recovered = recovered_clean.groupby('Country/Region')[recovered_date].sum()
print("\n--- Country-wise Recovered Cases ---")
print(country_recovered)
# Create Country-wise DataFrame
country_df = pd.DataFrame({ 'Confirmed': country_confirmed,'Deaths': country_deaths,'Recovered': country_recovered})
print("\n--- Combined Country-wise DataFrame ---")
print(country_df)

#Sort Countries by Confirmed Cases
print("\n--- Top 10 Countries by Confirmed Cases ---")
print(country_df.sort_values(by='Confirmed',ascending=False).head(10))

# Top 10 Countries by Deaths
print("\n--- Top 10 Countries by Deaths ---")
print(country_df.sort_values(by='Deaths',ascending=False).head(10))

# Top 10 Countries by Recovered Cases
print("\n--- Top 10 Countries by Recovered Cases ---")
print(country_df.sort_values(by='Recovered',ascending=False).head(10))

#Country with Maximum Confirmed Cases
print("\n--- Maximum Confirmed Cases ---")
print(country_df['Confirmed'].idxmax())
print(country_df['Confirmed'].max())

# Country with Minimum Confirmed Cases
print("\n--- Minimum Confirmed Cases ---")
print(country_df['Confirmed'].idxmin())
print(country_df['Confirmed'].min())

# India COVID-19 Analysis
print("\n--- INDIA COVID-19 ANALYSIS ---")
print(country_df.loc['India'])

#Search Specific Country
print("\n--- USA COVID-19 Analysis ---")
print(country_df.loc['US'])

# Calculate Death Percentage
country_df['Death_Percentage'] = (country_df['Deaths'] /country_df['Confirmed'] * 100)
print("\n--- Death Percentage ---")
print(country_df.sort_values(by='Death_Percentage',ascending=False).head(10))

#Calculate Recovery Percentage
country_df['Recovery_Percentage'] = (country_df['Recovered'] /country_df['Confirmed'] * 100)
print("\n--- Recovery Percentage ---")
print(country_df.sort_values(by='Recovery_Percentage',ascending=False ).head(10))


print("===========================================================================================================================")
print("                                                        DATA VISUALIZATION")
print("===========================================================================================================================")

if not os.path.exists("Graphs"):
    os.makedirs("Graphs")

# BAR CHART - TOP 10 CONFIRMED CASES
top_confirmed = country_df.sort_values( by='Confirmed',ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x=top_confirmed.index, y=top_confirmed['Confirmed'])
plt.title("Top 10 Countries - Confirmed Cases")
plt.xlabel("Country")
plt.ylabel("Confirmed Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Graphs/01_Confirmed_Cases.png",dpi=300, bbox_inches='tight')
plt.show()

# BAR CHART - TOP 10 DEATHS

top_deaths = country_df.sort_values(by='Deaths', ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x=top_deaths.index,y=top_deaths['Deaths'])
plt.title("Top 10 Countries - Deaths")
plt.xlabel("Country")
plt.ylabel("Deaths")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Graphs/02_Deaths.png",dpi=300, bbox_inches='tight')
plt.show()

# LINE CHART - COVID-19 CASES OVER TIME
plt.figure(figsize=(14, 6))
plt.plot( math_df.index,math_df['Confirmed'], label='Confirmed Cases')
plt.plot(math_df.index,math_df['Deaths'],label='Deaths')
plt.plot(math_df.index,math_df['Recovered'],label='Recovered Cases')
plt.title("COVID-19 Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Total Cases")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Graphs/04_COVID_19_Line_Chart.png", dpi=300, bbox_inches='tight')
plt.show()


# PIE CHART - TOP 5 COUNTRIES

top_5 = country_df['Confirmed'].sort_values(ascending=False).head(5)
plt.figure(figsize=(8, 8))
plt.pie(top_5,labels=top_5.index,autopct='%1.1f%%',startangle=90)
plt.title("Top 5 Countries - Confirmed Cases")
plt.savefig("Graphs/05_Top_5_Countries_Pie.png",dpi=300, bbox_inches='tight')
plt.show()


# HISTOGRAM - DAILY NEW CONFIRMED CASES

plt.figure(figsize=(10, 6))
sns.histplot(daily_new_df['Confirmed'],bins=30,kde=True)
plt.title("Distribution of Daily New Confirmed Cases")
plt.xlabel("Daily New Cases")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("Graphs/06_Daily_Cases_Histogram.png",dpi=300, bbox_inches='tight')
plt.show()


# HEATMAP - TOP 10 COUNTRIES OVER TIME

top_10_names = country_df['Confirmed'].nlargest(10).index
heatmap_df = confirmed_clean[confirmed_clean['Country/Region'].isin(top_10_names)].groupby('Country/Region').sum(numeric_only=True)
                    # Select last 12 date columns
heatmap_df = heatmap_df.iloc[:, -12:]
plt.figure(figsize=(14, 7))
sns.heatmap(heatmap_df,cmap='YlOrRd',annot=False)
plt.title("Top 10 Countries - COVID-19 Cases Heatmap")
plt.xlabel("Date")
plt.ylabel("Country")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Graphs/06_Daily_Cases_Histogram.png",dpi=300, bbox_inches='tight')
plt.show()

# 8. SCATTER PLOT - CONFIRMED VS DEATHS
plt.figure(figsize=(10, 6))
sns.scatterplot(data=country_df,x='Confirmed',y='Deaths')
plt.title("Confirmed Cases vs Deaths")
plt.xlabel("Confirmed Cases")
plt.ylabel("Deaths")
plt.tight_layout()
plt.savefig("Graphs/08_Confirmed_vs_Deaths.png",dpi=300, bbox_inches='tight')
plt.show()





