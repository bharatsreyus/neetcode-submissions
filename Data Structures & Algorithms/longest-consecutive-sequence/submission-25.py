class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)

        maxctr = 0
        for num in numSet:
            if num - 1 not in numSet: # Use this comparison instead of using a separate visited set!
                ctr = 1
                while num + ctr in numSet:
                    ctr += 1
                maxctr = max(maxctr, ctr)
        return maxctr
                

        