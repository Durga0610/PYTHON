n=int(input("Enter the number:"))
arr=[]
for i in range(n):
    num=int(input())
    arr.append(num)
x=int(input("Enter the number:"))
for i in arr:
    if i==x:
        print("found")
        break;
else:
    print("Not found")
