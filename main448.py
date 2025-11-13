numbers = input("введіть послідовність цілих чисел:")
num_spl = numbers.split()
num_map = map(int,num_spl)
num_list = list(num_map)
for i in range( 0 , len(num_list)-1,2):
    num_list[i] , num_list[i+1] = num_list[i+1] , num_list[i]
print(*num_list)