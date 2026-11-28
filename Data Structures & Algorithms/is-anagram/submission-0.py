class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        dictForS = {}
        dictForT = {}
        
        for i in range(len(s)):
            if (s[i] not in dictForS):
                dictForS[s[i]] = 1
            else:
                dictForS[s[i]] += 1
            if (t[i] not in dictForT):
                dictForT[t[i]] = 1
            else:
                dictForT[t[i]] += 1

        return dictForS == dictForT