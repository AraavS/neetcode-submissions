class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    # vaid until length of s = length of t
        # start with element in s
        # iterate through elements in t
        # when match found, replace s and t by removing items
        return True if sorted(s) == sorted(t) else False
