class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        sol = {}
        for count in range(len(numbers)):
            plus = numbers[i] + numbers[j]
            if plus == target:
                return [i+1, j+1]
            elif plus > target:
                j -= 1
            elif plus < target:
                i += 1