import pandas as pd

movies = pd.read_csv("data/movies.csv")

print(movies.head())          # first 5 rows
print(movies.shape)           # (rows, columns)
print(movies.isnull().sum())  # missing values in each column
print((movies["genres"] == "(no genres listed)").sum())