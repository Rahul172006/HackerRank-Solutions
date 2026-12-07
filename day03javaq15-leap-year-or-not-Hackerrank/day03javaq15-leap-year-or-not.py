year = int(input().strip())

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"The Given Year {year} is a Leap Year.")
else:
    print(f"The Given Year {year} is Not a Leap Year.")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna