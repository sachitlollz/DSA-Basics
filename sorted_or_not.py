#checking if the array is sorted or not 
arr= [1,2,2,3,4,5,6]
def is_sorted(arr):
    for i in range(len(arr)-1):
        if arr[i] > arr[i+1]:
            return False
    return True

print(is_sorted(arr))