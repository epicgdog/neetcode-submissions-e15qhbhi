from collections import deque

# subclass node with a val (a letter) then children array since can be more than 2
class Node:
    def __init__(self, val, children):
        self.val = val
        self.children = children

class PrefixTree:

    def __init__(self):
        # ROOT will indicate the top node; vals will otherwise be limited to 1 char
        self.tree = Node("ROOT", [])
        

    def insert(self, word: str) -> None:
        # loop through each char and if one of the children has that char we go down the tree and do that again

        word = word + "."
        word_length = len(word)
        q = deque()
        q.append(self.tree)
        i = 0

        while q and i < word_length:
            # remove the first thing in the queue
            # for each of its children, compare to first character
            # if none match, we place the character at that level and move to next character and stuff
            # if match, we add the match to the queue and break
            # repeat

            curr_node = q.popleft()
            found = False
            for child in curr_node.children:
                if child.val == word[i]:
                    found = True
                    q.append(child)
                    break

            if not found:
                new_node = Node(word[i], [])
                curr_node.children.append(new_node)
                q.append(new_node)

            i += 1
        


    def search(self, word: str) -> bool:
        return self.startsWith(word + ".")

    def startsWith(self, prefix: str) -> bool:
        q = deque()
        q.append(self.tree)
        i = 0
        prefix_length = len(prefix)

        while q and i < prefix_length: 
            curr_node = q.popleft()
            found = False
            for child in curr_node.children:
                if child.val == prefix[i]:
                    found = True
                    q.append(child)
                    i += 1
                    break

            if not found:
                return False
        return True
        
        