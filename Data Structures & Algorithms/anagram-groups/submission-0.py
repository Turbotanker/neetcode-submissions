class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myDict = {}

        for s in strs:
            count = [0] * 26

            for char in s:
                count[ord(char) - ord('a')] += 1

            key = tuple(count)

            if key not in myDict:
                myDict[key] = []

            myDict[key].append(s)

        return list(myDict.values())

        