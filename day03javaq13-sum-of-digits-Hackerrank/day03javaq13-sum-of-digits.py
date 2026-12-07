n = int(input().strip())

if 10 <= n <= 99:
    digit_sum = (n // 10) + (n % 10)
    print(f"Sum of Digit {n} is {digit_sum:03d}")
else:
    print("Invalid Input")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna