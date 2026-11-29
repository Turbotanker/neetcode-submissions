class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        start = []
        seen = set(nums)
        for num in seen:
            if num - 1 not in seen:
                start.append(num)
        longest = 0
        for num in start:
            length = 1
            while num + length in seen:
                length += 1
            longest = max(length, longest)
        return longest
