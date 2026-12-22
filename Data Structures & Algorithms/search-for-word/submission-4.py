class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # first find on the board where the first char of the word is
        # then backtrack algorithm on that, go in all directions basically to find where to go 

        len_word = len(word)
        x = len(board)
        y = len(board[0])
        visited = set()


        def backtrack(i, j, ch_idx):

            if ch_idx == len_word:
                return True # if we reach the end we must have found the word

            if i >= x or i < 0 or j >= y or j < 0:
                return

            pair = (i, j)
            if pair in visited: 
                return

            ch = word[ch_idx]
            if board[i][j] != ch:
                return

            visited.add(pair) # only if a valid square

            result = (
                backtrack(i+1, j, ch_idx+1) or backtrack(i-1, j, ch_idx+1) or backtrack(i, j+1, ch_idx+1) or backtrack(i, j-1, ch_idx+1)
            )

            visited.remove(pair)
            return result

        for i in range(x):
            for j in range(y):
                if board[i][j] == word[0]:
                    visited.clear()
                    if backtrack(i, j, 0): 
                        return True

        return False
        