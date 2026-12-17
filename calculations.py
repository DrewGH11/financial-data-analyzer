def return_percentage(initial_value, new_value):
    difference = abs(new_value) - abs(initial_value)
    
    return str(round((difference / initial_value) * 100, 2))  + "%"

"""initial_value = float(input(("Price before stock change: ")))
new_value = float(input(("Price after stock change: ")))

print(return_percentage(initial_value, new_value))"""

price_list = [100, 110, 99, 108.9]

def daily_percentage(price_list):
    return list_calculate("daily", price_list)

def list_calculate(calc_type, list_type):
    prices = []
    for index, price in enumerate(list_type):
        if calc_type == "daily" and index == 0:
            continue
        else:
            prices.append(float(return_percentage(list_type[index - 1] if calc_type == "daily" else (list_type[0] if calc_type == "cumulative" else list_type["N/A"]), price).strip("%")))
    return prices

def cumulative_percentage(price_list):
    return list_calculate("cumulative", price_list)


print(cumulative_percentage(price_list))