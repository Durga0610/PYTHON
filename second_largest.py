n=int(input("Enter a number:"))
arr=[]
for i in range(n):
    num=int(input())
    arr.append(num)
arr.sort()
print("second largest:",arr[-2])
