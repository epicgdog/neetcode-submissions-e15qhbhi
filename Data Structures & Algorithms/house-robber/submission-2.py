class Solution:
    def rob(self, nums: List[int]) -> int:
        # you either rob the house or you don't. 
        # what we can do is run through each item in nums
        # we decide to either pick that number + the max of the previous previous
        # or we take the max of the previous
        # we only save the max at each one and return the max at the end
        n = len(nums)
        r = [0] * n
        r[0] = nums[0]

        for i in range(1, n):
            if i == 1:
                r[i] = max(r[0], nums[i])
            else:
                r[i] = max(nums[i] + r[i-2], r[i-1])

        return r[n-1]