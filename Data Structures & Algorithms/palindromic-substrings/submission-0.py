class Solution:
    def countSubstrings(self, s: str) -> int:
        # wouldn't you do the 2d matrix again??
        # and then just do the for i, j again but this time count how many trues there are. 

        n = len(s)
        matrix = [[False] * n for _ in range(n)]

        count = 0
        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if i == j or (j == i+1 and s[i] == s[j]) or (s[i] == s[j] and matrix[i+1][j-1]):
                    matrix[i][j] = True
                    count += 1

        return count

        