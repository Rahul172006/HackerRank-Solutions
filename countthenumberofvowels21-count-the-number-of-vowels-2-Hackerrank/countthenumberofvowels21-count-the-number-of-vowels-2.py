s = input().rstrip("\r\n")

vowels = set("AEIOUaeiou")
count = sum(1 for ch in s if ch in vowels)

print(count)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna