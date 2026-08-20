# removing dupilcate fromm sorted array
arr= [1,2,2,3,4,5,6]
i=0

for j in range(0, len(arr)):
    if arr[i] != arr[j]:
        i+=1
        arr[i]=arr[j]

        

