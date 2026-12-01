class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        visited = set()
        numset = set(nums)
        numsetlist = list(numset)
        maxctr = 0
        for i in range(len(numsetlist)):
            if numsetlist[i] in visited:
                continue
            visited.add(numsetlist[i])
            ctr = 1
            currentnum = numsetlist[i] + 1
            while currentnum in numset:
                currentnum += 1
                visited.add(currentnum)
                ctr += 1
            maxctr = max(ctr, maxctr)
        return maxctr

        