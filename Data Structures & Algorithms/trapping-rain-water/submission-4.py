class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1

        store = 0
        leftMax, rightMax = height[left], height[right]
        while left < right :

            if leftMax <= rightMax:
                left += 1
                leftMax = max(height[left], leftMax)
                store += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(height[right], rightMax)
                store += rightMax - height[right]

        return store
