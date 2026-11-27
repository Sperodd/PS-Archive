import sys
sys.stdin = open('input.txt','r')
#B. Vanya and Lanterns
n, l = map(int, input().split())
lanterns = list(map(int, input().split()))

lanterns.sort()
cover = 0
for i in range(1, n): 
    cover = max(cover, lanterns[i] - lanterns[i-1])
        

print(max(cover / 2, lanterns[0] - 0, l - lanterns[-1]))
