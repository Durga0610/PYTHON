n = int(input("Enter the number: "))
arr = []
for i in range(n):
    num = int(input())
    arr.append(num)
largest = arr[0]
for i in arr:
    if i > largest:
        largest = i
print("Largest element:", largest)
