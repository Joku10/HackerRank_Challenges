Write a program to accept the element into an array and replace every element in the array with the sum of its every other element

# Enter your code here. Read input from STDIN. Print output to STDOUT
# Read the number of elements
n = int(input())

# Read the elements into a list
a = list(map(int, input().split()))

# Calculate the total sum of the array
total_sum = sum(a)

# Loop through each number in the array
for num in a:
    # Print the total sum minus the current number, separated by a space
    print(total_sum - num, end=" ")