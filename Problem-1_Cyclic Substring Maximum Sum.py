"""
Problem 1: Cyclic Substring Maximum Sum
========================================
Given a string S of lowercase English alphabets, each character has a value
equal to its position in the alphabet (a=1, b=2, ..., z=26).

Find the maximum possible sum of character values from any cyclic substring
such that no character appears more than once in the chosen substring.

Approach:
---------
1. Create a new string:
   S2 = S + S
   (to handle cyclic substrings)

2. Use sliding window + set:
   - Keep expanding window
   - If duplicate appears → shrink from left
   - Keep track of sum
3. Window size ≤ 26 (since only 26 unique chars exist)

Time Complexity:  O(n)  -- each character enters/exits the window at most once
Space Complexity: O(1)  -- at most 26 characters in the frequency map
"""

def max_cyclic_substring_sum(S):
    S2 = S + S
    seen = set()
    left = 0
    current_sum = 0
    max_sum = 0

    for right in range(len(S2)):
        while S2[right] in seen:
            seen.remove(S2[left])
            current_sum -= (ord(S2[left]) - ord('a') + 1)
            left += 1

        seen.add(S2[right])
        current_sum += (ord(S2[right]) - ord('a') + 1)

        # limit window size to len(S)
        if right - left + 1 > len(S):
            seen.remove(S2[left])
            current_sum -= (ord(S2[left]) - ord('a') + 1)
            left += 1

        max_sum = max(max_sum, current_sum)

    return max_sum