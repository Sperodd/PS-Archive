import sys
sys.stdin = open('input.txt','r')
#C. Numeric String Template
import sys
input = sys.stdin.readline

for _ in range(int(input())):
    n = int(input())
    arr = list(map(int, input().rstrip().split()))

    for _ in range(int(input())):
        s = list(input().rstrip())
        ans = True

        dic1 = {}
        dic2 = {}
        
        if len(s) != n:
            ans = False
        else:
            for i in range(n):
                if not arr[i] in dic1.keys() and not s[i] in dic2.keys():
                    dic1[arr[i]] = s[i]
                    dic2[s[i]] = arr[i]
    
                elif not arr[i] in dic1.keys() or not s[i] in dic2.keys() or dic1[arr[i]] != s[i] or dic2[s[i]] != arr[i]:
                    ans = False
                    break

        print('YES' if ans else 'NO')