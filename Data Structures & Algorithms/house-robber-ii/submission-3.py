class Solution:
    def rob(self, nums: List[int]) -> int:
        # ok this one you can't do the same approach asd house robber 1. 
        # because its in a loop, we can't do a bottom up thingy im pretty sure as 
        # that entails a linear thing where this is a closed loop
        # im going to think recursively i think first
        # ok so its actually just 2 bottom up traversals
        # what i realized is that doing the brute force dfs of the first 2 is that they generate cmopletely different trees, so i think you could just do them separately
        # plus they are all derived from the only the first 2, so im thinking you run them both and compare at the end which is bigger. 
        n = len(nums)

        if n == 0:
            return 0

        if n == 1:
            return nums[0]

        def dp(arr):
            prev1 = 0
            prev2 = 0
            for n in arr:
                curr = max(prev1, prev2 + n)
                prev2 = prev1
                prev1 = curr

            return prev1

        return max(dp(nums[:-1]), dp(nums[1:]))

        