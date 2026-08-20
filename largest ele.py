arr =[4,15,2,6,12]
largest = arr[0]
for i in range(1, len(arr)):
    if largest < arr[i]:
        largest = arr[i]
print(largest)


sec_largest = None
for i in range(1, len(arr)):
    if largest > arr[i] and (sec_largest is None or sec_largest < arr[i]):
        sec_largest = arr[i]
print(sec_largest)

