import sys

def find_home_address(doors, target):
    for idx, door in enumerate(doors):
        if door == target:
            return f"Door Number is {idx:03d}-DN"
    return "-1"

def main():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    doors = [int(x) for x in tokens[1:1 + n]]
    target = int(tokens[1 + n])

    print(find_home_address(doors, target))

if __name__ == "__main__":
    main()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna