
# [BOJ] 19637 - IF문 좀 대신 써줘

## 📌 Problem

| 항목 | 내용 |
|---|---|
| **Platform** | BOJ |
| **Problem Number** | 19637 |
| **Difficulty** | Silver 3 |
| **Algorithm** | Binary Search |
| **Language** | Python |
| **Problem Link** | [![Baekjoon](https://img.shields.io/badge/Baekjoon-Online%20Judge-0077C1?style=flat)](https://acmicpc.net/problem/19637) |
| **Solved Independently?** | ✅ |

---

## 💡 Approach

### 1. 문제 분석

요구사항은 간단히 수많은 구간이 나누어질 때 **입력값의 적절한 구간을 찾는 것.**
실제로 엄청나게 다양한 구간이 생겨날 수 있으므로 실제 문제처럼 `if`문 처리하는 것은 당연히 안된다... ㅋㅋ 여러 구간과 구간별 칭호를 빠른 시간 내에 탐색하여야 한다. 

이를 충족하기 위해서 **이진 탐색**을 사용할 수 있다. 

### 2. 핵심 아이디어

N개 이하의 구간 *(칭호의 개수$N$에서 겹치는 구간이 있을 수 있으므로)* 을 저장하고, 구간에 맞는 칭호를 매칭시킨다. 이후 특정 입력값이 들어갈 적절한 구간을 이진탐색을 사용해서 찾는다.

현재 풀이에서는 lower bound 방식을 사용하여 풀었다. 

### 3. 풀이 과정

1. N개 이하의 구간과, 각 구간에 맞는 칭호를 구해 놓는다.
2. 구간을 오름차순 정렬한다.
3. 입력값이 들어오면 이진탐색을 통해 적절한 구간의 위치를 구한다.
4. 이후 각 구간에 맞는 칭호를 출력한다.

## 💻 Code

[Solution](./solution.py)

## ⏱ Complexity Analysis

- **Time Complexity:** $O(N logN + M logN)$

- **Space Complexity:** $O(N)$

## 🔍 Retrospective

### 어려웠던 점

오랜만에 해서 이분탐색 구현이 기억이 안 났음. 또한 항상 생각하는 거지만 *lower bound*와 *upper bound*가 계속 헷갈린다. 

많이 아쉬운 점으로 칭호과 구간 처리가 있다. 굳이 리스트가 아니라 첫 번째 칭호만 저장하고, 이후 같은 구간이 나오면 넘어가는 방식으로 구현하는 것이 가독성 면에서도, 공간 복잡도 면에서도 좋았을 듯.

### 배운 점

대신 스스로 이분탐색을 구현하는 단계까지 왔다는 점에서 긍정적으로 볼 수 있을 거 같습니다. 저는 참고로 굳이 `bisect` 안쓰고 구현해보고 싶었습니다. 써도 무방할 듯.

### 다시 풀 때 주의할 점

left, right 주의해서 처리하기. 여러번 해도 헷갈리는 부분이니... 시뮬레이션이나 테스트 테이스를 좀 더 만들어서 처리하자. 

+나중에 기회가 된다면 칭호와 구간 저장을 좀 더 깔끔하게 처리해보고 싶음. 지금은 너무 지저분하다.

## 🏷 Tags

- Binary Search