class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        left = 0
        right = len(s1)

        mp1 = defaultdict(int)
        for ch in s1:
            mp1[ch] = mp1.get(ch, 0) + 1


        while right <= len(s2):
            
            mp2 = defaultdict(int)
            for ch in s2[left: right] :
                mp2[ch] = mp2.get(ch, 0) + 1    

            if mp1 == mp2 :
                return True

            left += 1
            right += 1
        
        return False