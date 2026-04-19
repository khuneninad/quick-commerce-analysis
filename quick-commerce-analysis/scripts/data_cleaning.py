import pandas as pd



def clean_data(df):
    
    # Remove nulls
    df = df.dropna()
    # Remove duplicates
    df = df.drop_duplicates()
    return df

print("Data cleaned successfully ✅")
#print(df.head())