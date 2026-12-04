class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if not s:
            return 0

        left = 0
        uniqueset = {s[0]}
        longest = 1

        for right in range(1, len(s)):
            
            while s[right] in uniqueset:
                uniqueset.remove(s[left])
                left += 1
            uniqueset.add(s[right])
            longest = max(longest, right - left + 1)

        return longest
