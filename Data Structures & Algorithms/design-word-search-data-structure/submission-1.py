class WordDictionary:

    def __init__(self):
        self.thing = {}
        self.delim = "*"
        

    def addWord(self, word: str) -> None:
        d = self.thing

        for ch in word: 
            if ch not in d:
                d[ch] = {}
            d = d[ch]

        d[self.delim] = self.delim
        

    def search(self, word: str) -> bool:
        l = len(word)
        # use dfs instead of a loop since we account for dots
        # dots need dfs because we need to find the path that works. 
        # what i had originally done was do that manually by looking at the front
        # however that's wrong obviously and fragile, couldn't do the edge cases

        def dfs(d, i):
            if i == l: 
                return self.delim in d and d != self.delim

            ch = word[i]
            if ch == '.':
                # we basically only get if any of the dfs works. 
                return any(  dfs(d[char], i+1) for char in d  )
            else: 
                if ch not in d: 
                    return False
                return dfs(d[ch], i+1)

        return dfs(self.thing, 0)
        



                

        
