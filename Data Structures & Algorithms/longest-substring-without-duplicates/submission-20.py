class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        charMap = dict()
        longest = 0

        for right in range(len(s)):

            if s[right] in charMap and charMap[s[right]] >= left:
                # after finding 1st dup, you jump to new position. now, if you find a dup that was previously there in s[:firstdup], you should not jump back to that position here. eg:'abcd<d><a>bcde'. if you remove all the chars from map, it will become costly, so the most important concept here is despite having those characters in the map, instead of removing it, you update left ptr only if the new update is higher than current left ptr. or left = max(left, charMap[s[right]] + 1)
                left = charMap[s[right]] + 1 
            
            charMap[s[right]] = right
            longest = max(longest, right - left + 1)

        return longest
