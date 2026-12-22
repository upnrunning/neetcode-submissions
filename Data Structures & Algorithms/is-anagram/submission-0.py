class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        first = [0] * 26
        second = [0] * 26
        for letter in s:
            first[ord(letter) - ord('a')] += 1
        for letter in t:
            second[ord(letter) - ord('a')] += 1
        return first == second