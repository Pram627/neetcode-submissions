class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        count, maxCount=1,1
        if nums == []:
            return 0
        for i in range( len(nums)-1):
            if nums[i+1] == nums[i]+1:
                count+=1
            elif nums[i+1] == nums[i]:
                continue
            else: 
                maxCount = max(maxCount, count)
                count=1
        return max(maxCount,count)