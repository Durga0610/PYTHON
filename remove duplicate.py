n=int(input("Enter the number:"))
arr=[]
for i in range(n):
    num=int(input())
    arr.append(num)
res=[]
for i in arr:
    if i not in res:
        res.append(i)
print(res)
        
