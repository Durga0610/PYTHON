n=int(input("Enter the no:"))
arr=[]
for i in range(n):
    num=int(input())
    arr.append(num)
target=int(input("Enter the no:"))
for i in range(n):
    for j in range(i+1,n):
        if arr[i]+arr[j]==target:
            print(arr[i],arr[j])
            
            
