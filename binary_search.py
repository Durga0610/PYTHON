n=int(input("Enter the no:"))
arr=[]
for i in range(n):
    num=int(input())
    arr.append(num)
arr.sort()
x=int(input("Enter the no:"))
low=0
high=n-1
while low<=high:
    mid=(low+high)//2
    if arr[mid]==x:
        print("found")
        break
    elif arr[mid]<x:
        low=mid+1
    else:
        high=mid-1
else:
    print("not found")
    
