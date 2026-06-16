Write a program to accept the elements into an array and replace every element in the array with the sum of left side element

# Enter your code here. Read input from STDIN. Print output to STDOUT
# Read the number of elements
n = int(input())

# Read the elements into a list (assuming space-separated input)
a = list(map(int, input().split()))

# Using 'current_sum' instead of 'sum' to avoid overwriting Python's built-in sum() function
current_sum = 0

# Loop through the list
for num in a:
    # Print the current sum on the same line with a space
    print(current_sum, end=" ")
    
    # Add the current number to the sum
    current_sum += num
