class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded = ""
        for word in strs:
            encoded += str(len(word)) + "@" + word
        return encoded

    def decode(self, s: str) -> List[str]:
        
        decoded =[]
        number = ""
        i = 0
        while i < len(s):
            ch = s[i]
            if ch.isdigit():
                number+= ch
            elif ch == '@':
                start = i + 1
                end = start + int(number)
                decoded.append(s[start: end])
                i = end
                number = ""
                continue
            else:
                break
            i += 1
        return decoded

