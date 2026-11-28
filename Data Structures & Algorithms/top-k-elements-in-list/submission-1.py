class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myDict = {}
        for i in range(len(nums)):
            if nums[i] in myDict:
                myDict[nums[i]] += 1
            else:
                myDict[nums[i]] = 1
        return(sorted(myDict, key=myDict.get, reverse=True)[:k])