def return_percentage(initial_price, final_price):
    result = ((abs(final_price) - abs(initial_price)) / initial_price) * 100

    return str(result) + "%"

print(return_percentage(10,100))

def daily_returns(price_list):
    prices = []
    for index, price in enumerate(price_list):
        if index > 0:
            prices.append(float(return_percentage(price_list[index - 1], price).strip("%")))
    return prices

price_list = [100, 110, 105, 120, 115]
print(daily_returns(price_list))

def cumulative_percentage(price_list):
    prices = []
    for index, price in enumerate(price_list):
        prices.append(float(return_percentage(price_list[0], price).strip("%")))
    return prices

print(cumulative_percentage(price_list))