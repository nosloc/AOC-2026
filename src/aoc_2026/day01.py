from math import prod


def solve(part, input):
    descending = False
    if part == 1:
        descending = True
    return return_top3(descending, input)


def return_top3(descending, input):
    numbers = [int(line.strip()) for line in input]
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1

    pairs = [(count, number) for number, count in counts.items()]

    sorted_pairs = sorted(pairs, reverse=descending)
    if len(sorted_pairs) < 3:
        print("Not enough different numbers")
    return prod([value for (_, value) in sorted_pairs][:3])
