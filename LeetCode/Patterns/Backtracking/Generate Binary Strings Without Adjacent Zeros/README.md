# 📝 Generate Binary Strings Without Adjacent Zeros (LeetCode)

🔗 [Problem Link](https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/)

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-orange) ![Language](https://img.shields.io/badge/Language-Python-blue)

### 💡 Tags
String, Backtracking, Bit Manipulation

### 🚀 Performance
- **Runtime:** N/A
- **Memory:** N/A

---

### 📜 Problem Description

You are given a positive integer  `n` .

A binary string  `x`  is  **valid**  if all substrings of  `x`  of length 2 contain  **at least**  one  `"1"` .

Return all  **valid**  strings with length  `n`  **,** in  *any*  order.

OriginalPython **Example 1:**

**Input:**  n = 3

**Output:**  ["010","011","101","110","111"]

**Explanation:**

The valid strings of length 3 are:  `"010"` ,  `"011"` ,  `"101"` ,  `"110"` , and  `"111"` .

**Example 2:**

**Input:**  n = 1

**Output:**  ["0","1"]

**Explanation:**

The valid strings of length 1 are:  `"0"`  and  `"1"` .

**Constraints:**

	
- `1 <= n <= 18`