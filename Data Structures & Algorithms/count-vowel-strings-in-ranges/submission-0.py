class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        prefix = [0] * (len(words) + 1)
        sol = []
        for k in range(len(words)):
            if words[k][0] in vowels and words[k][-1] in vowels:
                prefix[k + 1] = prefix[k] + 1
            else:
                prefix[k + 1] = prefix[k]
        
        for l,r in queries:
            sol.append(prefix[r + 1] - prefix[l])

        return sol