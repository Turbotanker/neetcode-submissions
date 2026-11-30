class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        sol = []
        totalMult = 1
        zeroCount = 0
        
        for i in range(len(nums)):
            if nums[i] != 0:
                totalMult *= nums[i]
            else:
                zeroCount += 1

        for i in range(len(nums)):
            if zeroCount > 1:
                sol.append(0)
            elif zeroCount == 1:
                if nums[i] == 0:
                    sol.append(totalMult)
                else:
                    sol.append(0)
            else:
                sol.append(totalMult // nums[i])
            
        
        return(sol)