class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        size = len(nums)
        output = list()

        for i in range(size-2):
            # avoid duplicate target
            if i>0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]

            left = i + 1
            right = size - 1
            while left < right:
                sum_ = nums[left] + nums[right]
                if sum_ > target:
                    right -= 1
                elif sum_ < target:
                    left += 1
                else:
                    output.append([-target, nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # avoid duplicate left and right
                    while left < right and nums[left-1] == nums[left]:
                        left += 1
                    # while left < right and nums[right+1] == nums[right]:
                    #     right -= 1
        
        return output