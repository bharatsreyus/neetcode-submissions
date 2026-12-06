class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        left, right = 0, len(s1)

        arr1, arr2 = [0]*26, [0]*26

        for i in range(len(s1)):
            arr1[ord(s1[i]) - ord('a')] += 1
            arr2[ord(s2[i]) - ord('a')] += 1

        matches = 0
        for i in range(26):
            matches += (1 if arr1[i] == arr2[i] else 0)

        while right < len(s2):

            if matches == 26:
                return True

            
            leftindex = ord(s2[left]) - ord('a')
            arr2[leftindex] -= 1
            if arr1[leftindex] == arr2[leftindex]:
                matches += 1
            elif arr1[leftindex] - 1 == arr2[leftindex]:
                matches -= 1
            left += 1

            rightindex = ord(s2[right]) - ord('a')
            arr2[rightindex] += 1
            if arr1[rightindex] == arr2[rightindex]:
                matches += 1
            elif arr1[rightindex] + 1 == arr2[rightindex]:
                matches -= 1
            right += 1

        return matches == 26
            
            