
# importing the necessary library files
import pandas as pd

# loading the dataset
data=pd.read_csv("data/online_retail.csv")
df=pd.DataFrame(data)

# exploring the dataset
print("="*100)
print("First 5 rows of the dataset\n")
print(data.head(),"\n")
print("Shape of the dataset\n")
print(data.shape,"\n")
print("Columns\n")
print(data.columns,"\n")
print("DataTypes\n")
print(data.dtypes,"\n")
print("Last 5 rows of the dataset\n")
print(data.tail(),"\n")
print("="*100,"\n\n")


# information and description about the dataset
print("="*100)
print("Information of the Dataset\n")
print(data.info(),"\n")
print("Description of the Dataset\n")
print(data.describe(include="all"),"\n")
print("="*100)


# Finding Missing Values
print("Missing values\n")
print(data.isnull().sum(),"\n")

# Finding the Duplicate values
print("Duplicate rows\n")
print(data.duplicated().sum(),"\n")

# Column name standardization
print("Standardization of the column names\n")
df.columns = df.columns.str.lower().str.strip().str.replace("_"," ")
print(df.columns)

# Data Type Fixes
df["invoicedate"] = pd.to_datetime(df["invoicedate"])
print(df["invoicedate"])


# Droping the duplicate datas
df.drop_duplicates(inplace=True)

# Handling the Missing description values
print(df[df["description"].isnull()].head())
df = df.dropna(subset=["description"])

#handling the custmer id
missed_values=(df["customerid"].isnull().sum()) / len(df) * 100
print(("Missing values of customerid in percesntage", missed_values))
df = df.dropna(subset=["customerid"])

#AFTER HANDLING THE MISSING, NULL, AND DUPLICATE VALUES
print(df.info(),"\n")
print(df.describe(include="all"),"\n")
print("Missing values\n")
print(df.isnull().sum(),"\n")
print("Duplicate rows\n")
print(df.duplicated().sum(),"\n")

# Saving the cleaned dataset into data folder
df.to_csv("data/cleaned_data.csv", index=False)
print("cleaned_data.csv has been successfully created")