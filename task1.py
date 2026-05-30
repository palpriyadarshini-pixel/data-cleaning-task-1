import pandas as pd
import numpy as np
#loading of dataset
df = pd.read_csv('dataset/netflix_titles.csv')
#show first 5 rows (Not thta important just for checking)
print("\nFirst 5 Rows:\n")
print(df.head())
#dataset info print
print("\nDataset Info:\n")
print(df.info())
#missing values extraction
print("\nMissing values:\n")
print(df.isnull().sum())
#handling of the missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Not Available')
df['country'] = df['country'].fillna('Unknown')
#drop rows where date_added is missing
df.dropna(subset=['date_added'],inplace=True)
#duplicates checking
print("\nDuplicates before removal:\n")
print(df.duplicated().sum())
#dropping of duplicates
df.drop_duplicates(inplace=True)
print("\nDuplicates after removal:\n")
print(df.duplicated().sum())
#standardising of texts
df['type'] = df['type'].str.strip().str.title()
df['country'] = df['country'].str.strip()
#cleaning of column names
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
#conversion of date format
df['date_added'] = df['date_added'].str.strip()
df['date_added'] = pd .to_datetime(df['date_added'],format='mixed',errors='coerce')
#fixing of datatype
df['release_year'] = df['release_year'].astype(int)
#final dataset info
print("\nFinal Dataset Info:\n")
print(df.info())
#save cleaned data set
df.to_csv('cleaned_data/netflix_cleaned.csv',index=False)
#final declaration
print("\nCleaned Dataset Has Been Saved Succesfully.\n")
#print of final data set
print("\nFinal Cleaned Dataset:\n")
print(df.head(20))