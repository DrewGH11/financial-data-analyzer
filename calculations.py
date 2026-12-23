def return_percentage(initial_value, new_value):
    difference = abs(new_value) - abs(initial_value)
    
    return str((difference / initial_value) * 100)  + "%"

"""initial_value = float(input(("Price before stock change: ")))
new_value = float(input(("Price after stock change: ")))

print(return_percentage(initial_value, new_value))"""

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

def average_daily_return(price_list):
    returns = daily_percentage(price_list)
    value = 0
    if len(returns) > 0:
        for price in returns:
            value += price
        return str(round(value / len(returns), 2)) + "%"

def variance(price_list):
    #find the mean of all daily percent changes
    return_average = 0
    for price in daily_percentage(price_list):
        return_average += price
    if len(price_list) < 3:
        return None
    else:
        return_average = return_average / len(daily_percentage(price_list))

    #find the difference between daily percents and the mean
    percentage_difference = []
    for price in daily_percentage(price_list):
        percentage_difference.append(price - return_average)

    #find variance
    for index, price in enumerate(percentage_difference):
        percentage_difference[index] = price ** 2
    return sum(percentage_difference) / (len(percentage_difference) - 1)

def volatility(price_list):
    variance_value = variance(price_list)
    return str(variance_value ** 0.5) + "%" if variance_value != None else "Price list must contain atleast 3 prices"

price_list = [100, 110, 99, 99]

print(daily_percentage(price_list))
print(cumulative_percentage(price_list))
print(average_daily_return(price_list))
print(variance(price_list))
print(volatility(price_list))