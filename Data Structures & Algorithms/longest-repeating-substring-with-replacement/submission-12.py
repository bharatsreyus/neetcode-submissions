class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0

        mp = defaultdict(int)

        res = 0
        maxf = 0

        while right < len(s):

            mp[s[right]] = mp.get(s[right], 0) + 1

            winLen = right - left + 1

            maxf = max(maxf, mp[s[right]])

            if winLen - maxf > k:
                mp[s[left]] -= 1
                left += 1
                winLen -= 1

            res = max(res, winLen)
            
            right += 1

        return res