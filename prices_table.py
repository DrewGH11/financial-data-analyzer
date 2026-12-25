import pandas as pd

prices = pd.read_csv('prices.csv')

def reveal_csv(file):
    read_file = pd.read_csv(file)
    if "Date" in read_file.columns and "Ticker" in read_file.columns and "Price" in read_file.columns:
        return read_file
    else:
        print("Error, missing column")

print(reveal_csv('prices.csv'))
print(reveal_csv('new_prices.csv'))    