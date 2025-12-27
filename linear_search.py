"""ls=[20,40,45,6,7.30,30]
key=24
for i in range(len(ls)):
    if ls[i] == key:
        print(f"element found at index{i}")
"""
from array import array

arr = array('i', [12, 45, 23, 67, 34])
key = 2

for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at index", i)
        break
else:
    print("Element not found")
