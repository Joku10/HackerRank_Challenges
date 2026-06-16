Write a program in C to update every array element with multiplication of previous and next numbers in array.

# Enter your code here. Read input from STDIN. Print output to STDOUT
# Read the number of elements
n = int(input())

# Read the array elements
arr = list(map(int, input().split()))

# Create an empty result list
ans = [0] * n

# Iterate through the list and calculate products
for i in range(n):
    if i == 0:
        # First element: product of itself and next
        ans[i] = arr[i] * arr[i + 1]
    elif i == n - 1:
        # Last element: product of itself and previous
        ans[i] = arr[i] * arr[i - 1]
    else:
        # Middle elements: product of previous and next
        ans[i] = arr[i - 1] * arr[i + 1]
    
    # Print the result followed by a space
    print(ans[i], end=" ")
