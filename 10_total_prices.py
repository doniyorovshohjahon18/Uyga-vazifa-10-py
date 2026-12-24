prices = [10_000, 20_000, 30_000, 40_000]
counts = [2, 3, 1, 4]
total_prices = list(map(lambda price, count: price * count, prices, counts))


print(total_prices)
