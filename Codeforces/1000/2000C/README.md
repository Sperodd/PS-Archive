
# [Codeforces] 2000C - Numeric String Template

## 📌 Problem

| 항목 | 내용 |
|---|---|
| **Platform** | Codeforces |
| **Problem Number** | 2000C |
| **Difficulty** | 1000  |
| **Algorithm** | Data Structures |
| **Language** |  Python|
| **Problem Link** | [![Codeforces](https://img.shields.io/badge/Codeforces-1F8ACB?logo=codeforces&logoColor=white)](https://codeforces.com/problemset/problem/2000/C) |
| **Solved Independently?** | ✅ |


## 💡 Approach

### 1. 문제 분석

일종의 패턴 분석? 특정 위치를 가진 정수가 들어오고, 그 정수와 알파벳 문자열의 패턴이 일대일 매칭되는지 확인하는 문제이다.  
예)  
*2, 4, 5, 4, 3 <-> a, r, d, r, w*


### 2. 핵심 아이디어

당근 빠따 알고리즘을 해본 사람들은 알겠지만 **해쉬**를 사용해야한다. 

현재 문제에서 요구하는 조건이 3가지가 있는데, 

1. 문자열의 길이가 정수의 길이($n$)과 같을 것.
2. 모든 정수가 알파벳과 매칭이 되야한다.
3. 모든 알파벳이 정수와 매칭이 되야한다.

결국 알파벳과 정수가 일대일매칭이 되는지 확인해야하므로 **알파벳을 키**로 하는딕셔너리 하나, **정수를 키**로 하는 딕셔너리 하나를 만들어서 각각 일치하는지 확인해야한다. 
### 3. 풀이 과정

1. 정수를 입력받는다
2. $m$개의 문자열을 입력받는다
3. 만약 문자열 길이가 $n$과 같지 않다면 바로 `False`
4. 만약 i번째 문자열, 정수가 dic2, dic2 모두에 입력되어있지 않다면 각각 매칭하여 입력해준다.
5. 만약 dic1, dic2, 둘 중 하나에 입력되어있다면 다른 값이 입력되어 있는지, 값이 같은지 확인한다. 값이 없거나 다르다면 `False`

## 💻 Code

[solution.py](./solution.py)

## ⏱ Complexity Analysis

- **Time Complexity:** $O(\sum m_t n_t)$
- **Space Complexity:** $O(n)$


## 🔍 Retrospective

### 어려웠던 점

처음에 문제를 제대로 안 읽어서 좀 헤맸다. 문제를 좀 잘 읽는 습관을 들여야 하는데...

문제를 잘 읽고 일대일 매칭 검사 문제라는 것을 알았으면 쉽게 풀릴 문제였음

### 배운 점

문제를 잘 읽고 풀자! 확실히 코드로 구현이 중요한게 아니라 알고리즘적인 접근이 더 중요한 듯

### 다시 풀 때 주의할 점

되돌아서 생각해보면 코드부터 생각할게 아니라 먼저 알고리즘부터 생각을 해봤어야 했음. 너무 손부터 나갔다.


## 🏷 Tags

