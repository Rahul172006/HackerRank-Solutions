ch = input().strip()[0]

if ch.isupper():
    print(f"The Given Character {ch} is Upper Case...")
elif ch.islower():
    print(f"The Given Character {ch} is Lower Case...")
elif ch.isdigit():
    print(f"The Given Character {ch} is Number...")
else:
    print(f"The Given Character {ch} is Symbol...")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna