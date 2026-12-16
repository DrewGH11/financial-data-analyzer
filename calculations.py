def return_percentage(initial_value, new_value):
    difference = abs(new_value) - abs(initial_value)
    
    return str(round((difference / initial_value) * 100, 2))  + "%"

"""initial_value = float(input(("Price before stock change: ")))
new_value = float(input(("Price after stock change: ")))

print(return_percentage(initial_value, new_value))"""

def daily_percentage(price_list):
    prices = []
    for index, price in enumerate(price_list):
        if index > 0:
            prices.append(float(return_percentage(price_list[index - 1], price).strip("%")))
    return prices

print(daily_percentage([]))