class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        visited = set()
        numset = set(nums)
        maxctr = 0
        for i in range(len(nums)):
            if nums[i] in visited:
                continue
            visited.add(nums[i])
            ctr = 1
            currentnum = nums[i] + 1
            while currentnum in numset:
                currentnum += 1
                visited.add(currentnum)
                ctr += 1
            maxctr = max(ctr, maxctr)
        return maxctr

        