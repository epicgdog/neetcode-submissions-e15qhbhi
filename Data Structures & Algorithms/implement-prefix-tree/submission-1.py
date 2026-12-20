from collections import deque

# subclass node with a val (a letter) then children array since can be more than 2
class Node:
    def __init__(self, val, children):
        self.val = val
        self.children = children

class PrefixTree:

    def __init__(self):
        self.tree = {}

    def insert(self, word: str) -> None:
        curr_d = self.tree
        word = word + "."
        for ch in word: 
            if ch not in curr_d:
                curr_d[ch] = {}
            # then we go down teh graph basically
            curr_d = curr_d[ch]

    def search(self, word: str) -> bool:
        return self.startsWith(word + ".")

    def startsWith(self, prefix: str) -> bool:
        curr_d = self.tree
        for ch in prefix: 
            if ch not in curr_d: 
                return False
            curr_d = curr_d[ch]
        return True
        
        