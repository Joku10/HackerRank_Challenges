Write a program in C to find if a given integer x appears more than n/2 times in a sorted array of n integers.

from collections import Counter

def find_majority(n, arr):
    if n == 0:
        print("No majority element found in the array")
        return

    # Count the frequency of every element in the array
    counts = Counter(arr)
    
    # Get the element with the highest frequency
    # .most_common(1) returns [(element, count)]
    element, count = counts.most_common(1)[0]
    
    if count > (n / 2):
        print(f"The majority element is : {element}")
    else:
        print("No majority element found in the array")

# Input handling
try:
    n = int(input())
    # This handles space-separated input robustly
    a = list(map(int, input().split()))
    find_majority(n, a)
except (ValueError, IndexError):
    # This catches errors if the input format is unexpected
    print("No majority element found in the array")
