import sys
from collections import Counter

def find_odd_balloon(balloons):
    counts = Counter(balloons)
    for color in balloons:
        if counts[color] % 2 == 1:
            return color
    return "All are even"

def main():
    tokens = sys.stdin.read().split()
    if not tokens:
        return
    n = int(tokens[0])
    balloons = tokens[1:1 + n]
    print(find_odd_balloon(balloons))

if __name__ == "__main__":
    main()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna