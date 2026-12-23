"""
1763. Longest Nice Substring
Easy

Question Link: https://leetcode.com/problems/longest-nice-substring/

A string s is nice if, for every letter of the alphabet that s contains, it appears both in uppercase and lowercase. For example, "abABB" is nice because 'A' and 'a' appear, and 'B' and 'b' appear. However, "abA" is not because 'b' appears, but 'B' does not.

Given a string s, return the longest substring of s that is nice. If there are multiple, return the substring of the earliest occurrence. If there are none, return an empty string.

 

Example 1:

Input: s = "YazaAay"
Output: "aAa"
Explanation: "aAa" is a nice string because 'A/a' is the only letter of the alphabet in s, and both 'A' and 'a' appear.
"aAa" is the longest nice substring.
Example 2:

Input: s = "Bb"
Output: "Bb"
Explanation: "Bb" is a nice string because both 'B' and 'b' appear. The whole string is a substring.
Example 3:

Input: s = "c"
Output: ""
Explanation: There are no nice substrings.
 

Constraints:

1 <= s.length <= 100
s consists of uppercase and lowercase English letters.


"""


class Solution:
    def longestNiceSubstring(self, s: str) -> str:

        #  First soltuion using Brute Force approach 


        def is_nice(substring):
            char_set = set(substring)
            for char in char_set:
                if char.islower() and char.upper() not in char_set:
                    return False
                if char.isupper() and char.lower() not in char_set:
                    return False
            return True

        max_length = 0
        longest_substring = ""

        for i in range(len(s)):
            for j in range(i + 1, len(s) + 1):
                substring = s[i:j]
                if is_nice(substring):
                    if len(substring) > max_length:
                        max_length = len(substring)
                        longest_substring = substring

        return longest_substring


        #  Second soltuion using dived and conquer approach 
class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        
        char_set = set(s)

        for i, c in enumerate(s):
            if c.swapcase() not in char_set:
                left = self.longestNiceSubstring(s[:i])
                right = self.longestNiceSubstring(s[i + 1 :])
                return left if len(left) >= len(right) else right

        return s

        #  Third soltuion using Sliding Window approach


class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        total_types = len(set(s.lower()))
        best = ""

        for target_types in range(1, total_types + 1):
            lower_cnt = [0] * 26
            upper_cnt = [0] * 26
            distinct = 0
            nice_types = 0
            left = 0

            for right, ch in enumerate(s):
                idx = ord(ch.lower()) - ord("a")
                is_lower = ch.islower()

                was_present = (lower_cnt[idx] > 0) or (upper_cnt[idx] > 0)
                was_nice = (lower_cnt[idx] > 0) and (upper_cnt[idx] > 0)

                if is_lower:
                    lower_cnt[idx] += 1
                else:
                    upper_cnt[idx] += 1

                is_present = (lower_cnt[idx] > 0) or (upper_cnt[idx] > 0)
                is_nice = (lower_cnt[idx] > 0) and (upper_cnt[idx] > 0)

                if not was_present and is_present:
                    distinct += 1
                if not was_nice and is_nice:
                    nice_types += 1

                while distinct > target_types:
                    out = s[left]
                    oidx = ord(out.lower()) - ord("a")
                    was_present = (lower_cnt[oidx] > 0) or (upper_cnt[oidx] > 0)
                    was_nice = (lower_cnt[oidx] > 0) and (upper_cnt[oidx] > 0)

                    if out.islower():
                        lower_cnt[oidx] -= 1
                    else:
                        upper_cnt[oidx] -= 1

                    is_present = (lower_cnt[oidx] > 0) or (upper_cnt[oidx] > 0)
                    is_nice = (lower_cnt[oidx] > 0) and (upper_cnt[oidx] > 0)

                    if was_nice and not is_nice:
                        nice_types -= 1
                    if was_present and not is_present:
                        distinct -= 1
                    left += 1

                if distinct == target_types and nice_types == target_types:
                    if (right - left + 1) > len(best):
                        best = s[left : right + 1]

        return best
    