import sys
sys.stdin = open('input.txt','r')
#Four Squares 
import math

INF = int(1e10)
dp = [INF] * 50001

dp[0] = 0; dp[1] = 1
sqrt = [1]
for i in range(2, 50001):
    r = math.isqrt(i)
    if r ** 2 == i:
        sqrt.append(i)
        dp[i] = 1
for i in range(2, 50001):
    for s in sqrt:
        if s > i:
            break
        dp[i] = min(dp[i], dp[s] + dp[i-s])
print(dp[int(input())])