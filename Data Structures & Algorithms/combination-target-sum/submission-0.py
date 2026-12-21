class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # find all combinations that add to the sum target
        # can't really looop over it twice or do that, numbers can be used any number of times
        # thinking of dfs immediately, i want to find all posssible combinatinos
        # so i'd probably pass in like an index and then a target 
        # in the helper it will basically call index + 1 and hten just index
        # and see if matches target.
        # problem with this is its index + 1 only

    
        r = []
        curr = []
        n = len(nums)

        # idea is, since this is a combinatino problem, numbers are either in the combination or not, so we make that binary decision if they are there or not
        def backtrack(i, curr_sum):
            if curr_sum == target: 
                r.append(curr[:])
                return

            if curr_sum > target or i == n:
                return # stop case

            # case where we stop using teh current number
            backtrack(i+1, curr_sum)

            # case where we use the current number
            curr.append(nums[i])
            backtrack(i, curr_sum + nums[i])
            curr.pop() # backtrack completely

        backtrack(0, 0)
        return r

            
        