class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ''

        left = 0
        right = 0

        mp1 = defaultdict(int)

        for ch in t:
            mp1[ch] += 1

        have, need = 0, len(mp1)

        mp2 = defaultdict(int)

        op = ''

        mp1keys = mp1.keys()

        while right < len(s):

            mp2[s[right]] += 1

            if mp2[s[right]] == mp1[s[right]]:
                have += 1

            # update only the left ptr and break out of the loop
            # all(mp2[k] >= mp1[k] for k in mp1keys) -> exceeds the time so use variables to keep the count and eliminate redundancy
            while have == need:

                if len(op) == 0 or (right - left + 1) < len(op):
                    op = s[left: right+1]

                mp2[s[left]] -= 1
                if s[left] in mp1 and mp2[s[left]] < mp1[s[left]]:
                    have -= 1
                left += 1

            right += 1

        return op
