class Solution:
    def climbStairs(self, n: int) -> int:
        # doing brute force by hand, i noticed that we are doing subproblems over and over again. 
        # for example, when doing n = 4, i noticed there's 5 total ways you can do it. 
        # as i was looking at solution, removing the first term (which is either a 1 or 2), the other numbers are the same as either 3 or 2's patterns. 
        # so basically you have to look at either n-1 or n-2 values. we have to calculate 1 and 2 manually i think. 

        r = []
        r.append(1)
        for i in range(1, n):
            if i == 1:
                r.append(2)
            else:
                r.append(r[i-1] + r[i-2])

        return r[n-1]

        