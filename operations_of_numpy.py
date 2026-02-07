import numpy as np

arr = np.array([0,1,2,3,4,5,6,7,8,9])
print(arr)


new_arr = arr.copy()
new_arr[new_arr % 2 != 0] = -1
print(new_arr)

arr_2d = arr.reshape(2, -1)
print(arr_2d)

even_sum = 0
for num in arr:
    if num % 2 == 0:
        even_sum += num

print(even_sum)
