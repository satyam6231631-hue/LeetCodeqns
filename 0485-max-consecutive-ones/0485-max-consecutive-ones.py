class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        ans=0
        i,j=0,0
        while(j<len(nums)):
            if nums[j]==1:
                ans=max(ans,j-i+1)
                j+=1
            else:
                i=j+1
                j=i
        return ans