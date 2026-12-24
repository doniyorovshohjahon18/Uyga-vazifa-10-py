def find_product(**products):
    count = 0
    for price in products.values():
        if price > 100_000:
            count += 1
    return count


print(find_product(telefon=1_500_000, daftar=20_000, sumka=150_000))
