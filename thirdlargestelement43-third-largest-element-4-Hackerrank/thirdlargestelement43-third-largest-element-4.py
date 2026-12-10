third = None

    for x in arr:
        if x == first or x == second or x == third:
            continue

        if first is None or x > first:
            third = second
            second = first
            first = x
        elif second is None or x > second:
            third = second
            second = x
        elif third is None or x > third:
            third = x

    return third if third is not None else -1


def main():
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return

    n = int(data[0])
    arr = [int(val) for val in data[1 : 1 + n]]
    print(third_distinct_largest(arr))


if __name__ == "__main__":
    main()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna