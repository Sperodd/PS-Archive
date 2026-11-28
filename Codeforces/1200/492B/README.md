
# [Codeforces] 492B - Vanya and Lanterns

## 📌 Problem

| 항목 | 내용 |
|---|---|
| **Platform** | Codeforces |
| **Problem Number** | 492B |
| **Difficulty** | 1200  |
| **Algorithm** | Math |
| **Language** | Python |
| **Problem Link** | [![Codeforces](https://img.shields.io/badge/Codeforces-1F8ACB?logo=codeforces&logoColor=white)](https://codeforces.com/problemset/problem/492/B) |
| **Solved Independently?** | ❌ |


## 💡 Approach

### 1. 문제 분석

$l$ 길이의 길 위에 $n$개의 랜턴이 있다. 랜턴이 모든 길 위를 비춰야한다고 가정할 때, 랜턴의 최소 범위 d를 구하라.

### 2. 핵심 아이디어

랜턴이 비춰야하는 구간의 범위는 딱 3가지로 나눌 수 있다.

1. 0부터 첫번째 랜턴까지 거리
2. $0 \sim  n$ 랜턴의 사이 거리 중 가장 큰 거리의 절반
3. 마지막 랜턴부터 $l$까지의 거리

다음 3가지 거리를 구하고, 그 중 가장 큰 거리가 정답이 된다. 

### 3. 풀이 과정

1. $n$,  $l$과 랜턴등을 입력받는다. 
2. 위의 3가지 거리를 구한다.
3. 출력한다.

## 💻 Code

[solution.py](./solution.py)

## ⏱ Complexity Analysis

- **Time Complexity:** $O(n \log n)$
- **Space Complexity:** $O(n)$


## 🔍 Retrospective

### 어려웠던 점

이분탐색으로 풀려다 고생했습니다.. ㅋㅋ 그래서 풀이 보고 좀 맥이 풀렸어요

나의 코드:
```
#B. Vanya and Lanterns
n, l = map(int, input().split())
lanterns = list(map(int, input().split()))
 
lanterns.sort()
cover = 0
for i in range(1, n): 
    cover = max(cover, lanterns[i] - lanterns[i-1])
 
def check(d):
    if lanterns[0] - 0 > d or l - lanterns[-1] > d or cover > 2 * d:
        return False
 
    return True
 
left = 0.0; right = l
while right - left > 0.000000001:
    mid = (left + right) / 2
    if check(mid):
        right = round(mid, 100)
    else:
        left = round(mid, 100)
print(mid)
```

### 배운 점


역시 수학적 통찰 > 알고리즘이다. 굳이 d를 찾겠다고 이분탐색을 하다가 고생만 했다. 한걸음 멀리서 볼 필요가 있다. 

나도 이런 문제를 잘 풀고 싶어.. ㅜ.ㅜ

### 다시 풀 때 주의할 점

알고리즘에 매몰되지 마! 그냥 풀었으면 이미 진작에 풀었겠다. 수학적인 통찰력을 좀 기르고 싶다는 생각. 




## 🏷 Tags

- Math
