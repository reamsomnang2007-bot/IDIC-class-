def custom_range(start, stop, step = 1):
    items = []
    while start < stop:
        items.append(start)
        start += step
    return items

result = custom_range(1, 10, 3)
print(result)