# Data Cleaning Summary

## Dataset

Online Retail Dataset

## Objective

The objective of this task was to clean and preprocess a raw retail dataset by identifying and handling missing values, duplicate records, inconsistent formats, and incorrect data types.

## Initial Data Quality Issues

### Missing Values

* Description: 1,454 missing values
* CustomerID: 135,080 missing values

### Duplicate Records

* Duplicate rows found: 5,268

## Cleaning Steps Performed

### 1. Data Exploration

* Examined dataset structure using:

  * head()
  * tail()
  * shape
  * columns
  * dtypes
  * info()
  * describe()

### 2. Missing Value Analysis

* Identified missing values using isnull().sum().
* Removed rows with missing Description values.
* Removed rows with missing CustomerID values.

### 3. Duplicate Removal

* Identified duplicate records using duplicated().
* Removed duplicate rows using drop_duplicates().

### 4. Column Name Standardization

* Converted column names to lowercase.
* Removed leading and trailing spaces.

### 5. Data Type Conversion

* Converted InvoiceDate column to datetime format using pandas.

## Result

* Dataset cleaned successfully.
* Missing values removed from critical columns.
* Duplicate records removed.
* Data types standardized.
* Cleaned dataset exported as cleaned_data.csv.

## Output File

data/cleaned_data.csv
