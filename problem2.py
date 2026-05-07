# Problem 2: Store user inputs and compute range

numbers = []

while True:
    value = float(input("Enter value (or 0 to end): "))

    if value == 0:
        break

    numbers.append(value)

# Display list
print(numbers)

# Ensure list is not empty before calculating range
if len(numbers) > 0:
    highest = max(numbers)
    lowest = min(numbers)
    range_value = highest - lowest

    print(f"Range= {range_value}")
else:
    print("No numbers were entered.")
