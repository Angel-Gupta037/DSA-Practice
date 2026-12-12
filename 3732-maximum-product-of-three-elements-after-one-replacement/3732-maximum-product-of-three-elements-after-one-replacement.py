class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = float("-inf")
        max2 = float("-inf")
        for e in nums:
            if max1 < abs(e):
                max2 = max1
                max1 = abs(e)
            elif max2 < abs(e):
                max2 = abs(e)
        return 10**5 * max1 * max2