Write a program to count the number of zeros and ones in an array

# Enter your code here. Read input from STDIN. Print output to STDOUT
# Read the number of elements
n = int(input())

# Read the array elements (assuming space-separated input)
arr = list(map(int, input().split()))

zero = 0

# Loop through the list to count zeros
for num in arr:
    if num == 0:
        zero += 1

# Calculate ones (assuming the array only contains 0s and 1s)
one = n - zero

# Print the results
print(f"zc = {zero}")
print(f"oc = {one}")