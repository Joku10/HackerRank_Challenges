
Write a program to accept the elements into an array and replace every element in the array with the sum of its right side

n = int(input())
a = list(map(int, input().split()))
current_sum = sum(a)

for i in range(n):
    current_sum = current_sum - a[i]
    print(current_sum, end=" ")