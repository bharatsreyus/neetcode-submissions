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

            index = ord(s2[right]) - ord('a')
            arr2[index] += 1
            if arr2[index] == arr1[index]:
                matches += 1 # before: it was not equal. after: it was equal.
            elif arr1[index] + 1 == arr2[index]:
                matches -= 1 # before: it was equal. after: it was not equal.

            index = ord(s2[left]) - ord('a')
            arr2[index] -= 1
            if arr2[index] == arr1[index]:
                matches += 1 # before: it was not equal. after: it was equal.
            elif arr1[index] - 1 == arr2[index]:
                matches -= 1 # before: it was equal. after: it was not equal.

            right += 1
            left += 1
            

        return matches == 26
            
            