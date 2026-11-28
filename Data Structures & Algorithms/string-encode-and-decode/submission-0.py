class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for string in strs:
            length = len(string)
            encoded_string += str(length) + "#" + string
        return encoded_string
    def decode(self, s: str) -> List[str]:
        i = 0
        decoded_strs = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            start = j + 1
            decoded_strs.append(s[start : start + length])
            i = start + length
        return decoded_strs