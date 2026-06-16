# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
for i in range(1,n+1):
    print(l[-i],end=' ')
