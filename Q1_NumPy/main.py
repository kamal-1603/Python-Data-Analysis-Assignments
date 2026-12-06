
import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

print("Odd Index Elements:", arr[1::2])

new_arr = arr + 5
print("Array after adding 5:", new_arr)
