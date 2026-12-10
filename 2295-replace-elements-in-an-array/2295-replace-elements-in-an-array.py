class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos={v : i for i,v in enumerate(nums)}
        for x,y in operations:
           idx=pos[x] #locate x in nums,we'll find index of it
           nums[idx]=y #change the value at that idx in nums
           pos[y]=idx 
           del pos[x]
        return nums
        