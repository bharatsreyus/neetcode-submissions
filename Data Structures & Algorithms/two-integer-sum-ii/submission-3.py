class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            find = target - numbers[i]
            left = i+1
            right = len(numbers) - 1
            while left <= right:
                mid = left + (right - left) // 2 # size of remaining arr / 2
                if numbers[mid] == find:
                    return [i+1, mid+1]
                elif numbers[mid] < find:
                    left = mid + 1
                else:
                    right = mid - 1
        return []
