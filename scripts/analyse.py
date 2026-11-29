import pandas as pd

data = pd.read_csv("data/data.csv")

print("Temperature Summary:")
print(data["Temperature"].describe())

average = data["Temperature"].mean()
print("Average temperature:", average)