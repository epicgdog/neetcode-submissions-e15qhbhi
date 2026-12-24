class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # dfs problem, go thorugh each height and calculate where the water flows
        # the edges around it are like 0s, because edges can flow anywhere and 0 is low heihgt so yeah
        # also return only pacific or atlantic
        # pacific is like the edge it encounters is top or left so j-1 and i-1
        # atlantic is i+1 and j+1
        # i looked at the hint and it said to use DFS on the edges
        # instead of calculating water downhill, we calculate the reverse
        # this actually helps me because i was stuck with trying to figure out how to deal with the same water next to each other and my algo would've timed out. 


        x = len(heights)
        y = len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(r, c, visited, prev_h):
            if r < 0 or c < 0 or r >= x or c >= y or (r, c) in visited or heights[r][c] < prev_h:
                return

            visited.add((r, c))
            dfs(r+1, c, visited, heights[r][c])
            dfs(r-1, c, visited, heights[r][c])
            dfs(r, c+1, visited, heights[r][c])
            dfs(r, c-1, visited, heights[r][c])

        # left and right
        for r in range(x):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, y-1, atlantic, heights[r][y-1])

        # top and bottom
        for c in range(y):
            dfs(0, c, pacific, heights[0][c])
            dfs(x-1, c, atlantic, heights[x-1][c])

        return [ [r, c] for r, c in pacific & atlantic]
        