import sys
sys.stdin = open('input.txt','r')
#IF문 좀 대신 써줘
import sys
input = sys.stdin.readline
N, M = map(int, input().rstrip().split())

dic = {}
for i in range(N):
    title, combat = input().rstrip().split()
    if int(combat) in dic.keys():
        dic[int(combat)].append(title)
    else:
        dic[int(combat)] = [title]

dic_keys = sorted(list(dic.keys()))
def find_good_combat(n):
    l = 0; r = len(dic_keys)
    while l < r:
        mid = (l + r) // 2
        if dic_keys[mid] < n:
            l = mid + 1
        elif dic_keys[mid] > n:
            r = mid
        elif dic_keys[mid] == n:
            # print(f'i find good mid combat: {dic_keys[mid]}')
            return dic_keys[mid]
        
    # print(f'i find good combat: {dic_keys[l]}')
    return dic_keys[r]

for _ in range(M):
    combat = int(input())
    # print(f'combat = {combat}, dic_keys = {dic_keys}')
    good = find_good_combat(combat)
    print(dic[good][0])