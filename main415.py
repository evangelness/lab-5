numbers = input("введіть числа рядка:")
elements_num = numbers.split(",")
select_num = elements_num[::2]
print(",".join(select_num))