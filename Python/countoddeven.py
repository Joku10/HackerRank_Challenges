# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
a = list(map(int, input().split()))

# Count how many numbers are odd directly
odd = sum(1 for num in a if num % 2 == 1)

print(f"Odd = {odd}")
print(f"Even = {n - odd}")
