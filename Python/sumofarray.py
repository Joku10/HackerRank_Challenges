# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
l = list(map(int, input().split()))
s = 0

# Change the range to start at 0 and stop before n
for i in range(n):  
    s = s + l[i]
    
print(s)
