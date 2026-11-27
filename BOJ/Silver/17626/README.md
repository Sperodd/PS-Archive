
# [BOJ] 17626 - Four Squares

## 📌 Problem

| 항목 | 내용 |
|---|---|
| **Platform** | BOJ |
| **Problem Number** | 17626 |
| **Difficulty** | Silver 3 |
| **Algorithm** | Dynamic Programming |
| **Language** | Python(PyPy3) |
| **Problem Link** | [![Baekjoon](https://img.shields.io/badge/Baekjoon-Online%20Judge-0077C1?style=flat)](https://acmicpc.net/problem/17626) |
| **Solved Independently?** | ✅ |

---

## 💡 Approach

### 1. 문제 분석

50000 이하의 자연수를 제곱수의 합으로 표현하는 문제. 최소 개수의 제곱수 합을 구하라. 

### 2. 핵심 아이디어

dp[n]에 n을 만들 수 있는 최소 개수를 기록한다. 자연수 n보다 작은 제곱수 s가 있다고 했을 때, 최소 개수 후보는 dp[s] + dp[i-s]가 되지 않을까? 하는 아이디어. 어차피 n <= 50000이므로, dp로 만들기 충분하다라는 판단.

### 3. 풀이 과정

1. dp를 선언한다. (n <= 50000)
2. dp를 순회하면서 만약 i가 제곱수라면 dp[i] = 1로 기록, sqrt 배열에 저장해놓는다.
3. dp를 순회하면서 i보다 작은 sqrt의 dp[s] + dp[i-s]로 업데이트 시킨다.

## 💻 Code

[solution.py](./solution.py)

## ⏱ Complexity Analysis

- **Time Complexity:** $O(N \sqrt{N})$
- **Space Complexity:** $O(N)$

---

## 🔍 Retrospective

### 어려웠던 점

생각보다 잘 풀었다고 생각했는데 Python3로 제출했을 때 시간초과가 나서 놀랐음. PyPy3로는 되긴 함. 

아래 코드로 제출해도 Python3는 시간초과가 나는데, 아마 어쩔 수가 없는듯? 파이썬이 워낙 느려서
```
import math

n = int(input())
dp = [0] * (n + 1)

for i in range(1, n + 1):
    dp[i] = i  # 최악의 경우 1^2의 합

    for j in range(1, math.isqrt(i) + 1):
        dp[i] = min(dp[i], dp[i - j*j] + 1)

print(dp[n])
```

### 배운 점

사실 DP보다 더 좋은 풀이가 있는데, 수학적 성질을 사용하면 더 빠르게 풀 수 있다고 한다. 

>사실 이 문제는 라그랑주의 네 제곱수 정리와 르장드르의 세 제곱수 정리를 이용하면 더 빠르게 풀 수 있어.
답은 무조건 1, 2, 3, 4 중 하나야.
> - 1개: N이 완전제곱수
> - 4개: $N = 4^a(8b+7)$ 형태
> - 3개: 두 조건에 해당하지 않고 두 제곱수의 합으로 표현할 수 없는 경우
> - 2개: 두 완전제곱수의 합으로 표현 가능

```
import math

n = int(input())

if math.isqrt(n) ** 2 == n:
    print(1)
    exit()

temp = n
while temp % 4 == 0:
    temp //= 4

if temp % 8 == 7:
    print(4)
    exit()

for i in range(1, math.isqrt(n) + 1):
    j = math.isqrt(n - i*i)
    if i*i + j*j == n:
        print(2)
        exit()

print(3)
```

### 다시 풀 때 주의할 점

크게 없을 듯. 아마 dp로 풀 때는 풀어도... 시간 복잡도를 한 번 더 살펴보자. 파이썬은 느리니깐...

---

## 🏷 Tags

- Dynamic Programming
- Math