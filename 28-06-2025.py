#Find second largest
'''
arr=[13,35,7,46,10]
largest=-1
second=-1
for num in arr:
    if num>largest:
        second=largest
        largest=num
    elif num!=largest and num>second:
     second=num
if second!=-1:
    print(second)
else:
    print(-1)
'''
#Max Consecutive Bit

arr = [0,1,0,0,1]
count = 1
max_count = 1
for i in range(1, len(arr)):
    if arr[i] == arr[i - 1]:
        count += 1
    else:
        count = 1
    if count > max_count:
        max_count = count
print(max_count)

    
