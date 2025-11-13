numbers = input("введіть список цілих чисел:")
num_spl = numbers.split()
num_map = map(int,num_spl)
num_list = list(num_map)

result = []

for num in num_list :
    if num_list.count(num) == 1:
        result.append(num)
print(*result)