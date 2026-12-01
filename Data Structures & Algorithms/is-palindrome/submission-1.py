class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtereds = ''
        for ch in s:
            if ch.isalnum():
                filtereds += ch.lower()
        return filtereds == filtereds[::-1]