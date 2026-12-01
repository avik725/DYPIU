def fractional_knapsack(items, capacity):
    ratio_items = []
    for value, weight, in items:
        ratio_items.append((value/weight, value, weight))

    ratio_items.sort(reverse=True)
    total = 0

    for ratio, value, weight in ratio_items:
        if capacity == 0:
            break

        take = min(weight, capacity)
        total += value * take / weight
        capacity -= take

    print("Maximum Value: ", total)

items = [(90, 20), (80, 30), (50, 15)]
capacity = 50

fractional_knapsack(items, capacity)