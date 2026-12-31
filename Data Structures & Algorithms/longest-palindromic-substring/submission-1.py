class Solution:
    def longestPalindrome(self, s: str) -> str:
        # most basic: two pointers and then is palindrome on the substring generated
        # one pointer just keeps going
        # move the other pointer if not palindrome, reset count
        # count length and replace if larger than max
        # ok the solution is to use a 2d matrix to store if the substring is a palindrome or not
        # the idea is that the correct recurrence relation to look at is that palindromes depend on the outside being the same and the rest of the inside being the same. 
        # so what i'm thinking is nested for loop and then for each 
        n = len(s)
        matrix = [[False] * n for _ in range(n)]
        longest = 0
        r = ""

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if i == j or (j == i+1 and s[i] == s[j]) or (s[i] == s[j] and matrix[i+1][j-1]):
                    matrix[i][j] = True
                    if j - i + 1 > longest:
                        longest = j-i + 1
                        r = s[i:j+1]

        return r

        







        