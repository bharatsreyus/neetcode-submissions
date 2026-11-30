class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productbefore = [1]
        productafter = [1]
        size = len(nums)

        prod = 1
        for i in range(size):
            if i != 0:
                prod *= nums[i-1]
                productbefore.append(prod)

        prod = 1
        for i in range(size -1, -1, -1):
            if i != size-1:
                prod *= nums[i+1]
                productafter.append(prod)

        output = []
        for i in range(size):
            output.append(productbefore[i] * productafter[size - i -1])

        return output

