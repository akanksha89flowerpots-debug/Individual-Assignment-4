# Problem 1: Find the day with the highest sales

# List of days
Week_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Corresponding sales
Sale_list = [50, 75, 150, 125, 100]

# Find max sales value
max_sales = max(Sale_list)

# Find index of max sales
max_index = Sale_list.index(max_sales)

# Get corresponding day
max_day = Week_list[max_index]

# Output results
print(f"The Max sales is $ {max_sales}")
print(f"The Max sales day is {max_day}")
